import pandas as pd
from sqlalchemy import create_engine, text
import time
# CONFIG
CSV_PATH = "../database/KARIBEA_DATA_MASTER.csv"
CHUNK_SIZE = 25_000
DB_URL = "postgresql://postgres:PIkPGkXLrZhotzUHFOTdrNRlleWNRrrd@switchback.proxy.rlwy.net:46959/railway"

engine = create_engine(
    DB_URL,
    pool_pre_ping=True,
    pool_size=1,
    max_overflow=0
)
print("ETL Karibea → Railway iniciado")

# RESET TOTAL
with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS fact_sales"))
    conn.execute(text("DROP TABLE IF EXISTS dim_products"))
    conn.execute(text("DROP TABLE IF EXISTS dim_customers"))
    conn.commit()
print("Tablas eliminadas")
# CREACIÓN DE TABLAS
with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE dim_customers (
        customer_id TEXT PRIMARY KEY,
        customer_name TEXT,
        gender TEXT,
        age INT,
        customer_type TEXT,
        cohort TEXT,
        city TEXT,
        region TEXT,
        climate TEXT
    );
    """))

    conn.execute(text("""
    CREATE TABLE dim_products (
        product_id INT PRIMARY KEY,
        product TEXT,
        category TEXT,
        subcategory TEXT
    );
    """))

    conn.execute(text("""
    CREATE TABLE fact_sales (
        transaction_id TEXT,
        datetime TIMESTAMP,
        customer_id TEXT,
        product_id INT,
        quantity INT,
        unit_cost NUMERIC,
        base_price NUMERIC,
        discount_pct NUMERIC,
        final_price NUMERIC,
        total_sales NUMERIC,
        gross_margin NUMERIC,
        payment_method TEXT,
        order_status TEXT,
        rating NUMERIC
    );
    """))

print("Tablas creadas")
# ESTADOS EN MEMORIA
known_customers = set()
product_map = {}
next_product_id = 1

# LECTURA POR CHUNKS
csv_iter = pd.read_csv(
    CSV_PATH,
    chunksize=CHUNK_SIZE,
    parse_dates=["Datetime"]
)

for i, chunk in enumerate(csv_iter, 1):

    print(f"\nChunk {i}")
    # DIM CUSTOMERS
    dim_customers = chunk[[
        'Customer_ID', 'Customer_Name', 'Gender', 'Age',
        'Customer_Type', 'Cohort', 'City', 'Region', 'Climate'
    ]].drop_duplicates()

    dim_customers.columns = [
        'customer_id', 'customer_name', 'gender', 'age',
        'customer_type', 'cohort', 'city', 'region', 'climate'
    ]

    dim_customers = dim_customers[
        ~dim_customers['customer_id'].isin(known_customers)
    ]

    if not dim_customers.empty:
        dim_customers.to_sql(
            "dim_customers",
            engine,
            if_exists="append",
            index=False,
            chunksize=500,
            method="multi"
        )
        known_customers.update(dim_customers['customer_id'])

    # DIM PRODUCTS
    products = chunk[['Product', 'Category', 'Subcategory']].drop_duplicates()

    new_products = []
    for _, r in products.iterrows():
        if r['Product'] not in product_map:
            product_map[r['Product']] = next_product_id
            new_products.append(
                (next_product_id, r['Product'], r['Category'], r['Subcategory'])
            )
            next_product_id += 1

    if new_products:
        pd.DataFrame(
            new_products,
            columns=['product_id', 'product', 'category', 'subcategory']
        ).to_sql(
            "dim_products",
            engine,
            if_exists="append",
            index=False,
            chunksize=500,
            method="multi"
        )

    # FACT SALES
    chunk['product_id'] = chunk['Product'].map(product_map)

    fact_sales = chunk[[
        'Transaction_ID', 'Datetime', 'Customer_ID', 'product_id',
        'Quantity', 'Unit_Cost', 'Base_Price', 'Discount_Pct',
        'Final_Price', 'Total_Sales', 'Gross_Margin',
        'Payment_Method', 'Order_Status', 'Rating'
    ]]

    fact_sales.columns = [
        'transaction_id', 'datetime', 'customer_id', 'product_id',
        'quantity', 'unit_cost', 'base_price', 'discount_pct',
        'final_price', 'total_sales', 'gross_margin',
        'payment_method', 'order_status', 'rating'
    ]

    fact_sales.to_sql(
        "fact_sales",
        engine,
        if_exists="append",
        index=False,
        chunksize=1_000,
        method="multi"
    )

    print(f"Chunk {i} insertado")
    time.sleep(0.3)

print("\n CARGA COMPLETA FINALIZADA")
