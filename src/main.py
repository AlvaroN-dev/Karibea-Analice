"""
This script runs the historical data generation process (2015-2025).
It integrates logic for:
- Trend Analysis (Product Lifecycle)
- Customer CRM (Cohorts & Retention)
- Financials (Pricing, Margins, Discounts)
- Marketing Attribution (Traffic Sources)
- Basket Analysis (Cross-selling)
"""
import csv
import time
import random
import numpy as np
import pandas as pd
from datetime import datetime
from pathlib import Path
import config as cfg
import engines as eng
BASE_DIR = Path(__file__).resolve().parent.parent 
OUTPUT_DIR = BASE_DIR / "database"
OUTPUT_FILE = OUTPUT_DIR / "KARIBEA_DATA_MASTER.csv"
def run_simulation():
    # 1. SETUP ENVIRONMENT
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)  
    print(f"STARTING KARIBÉA SIMULATION (2015-2025)...")
    print(f"Output Target: {OUTPUT_FILE}")
    # 2. DEFINE CSV STRUCTURE
    headers = [
        'Datetime','Year','Month','Day','Day_Name','Hour', 
        'Transaction_ID','Customer_ID','Customer_Name', 'Gender', 'Age', 
        'Customer_Type','Cohort','City','Region', 'Climate', 
        'Marketing_Source',
        'Category','Subcategory','Product','Quantity', 
        'Unit_Cost','Base_Price','Discount_Pct','Campaign','Final_Price',
        'Total_Sales','Gross_Margin', 
        'Payment_Method','Order_Status','Rating','Review_Text'
    ]
    # 3. START PROCESS STREAM
    with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        # Simulation Timeline
        start_date = datetime(2015, 1, 1)
        end_date = datetime(2025, 11, 30)
        date_range = pd.date_range(start=start_date, end=end_date, freq='D')
        # Key Dates 
        vat_free_days = {
            '2020-06-19', '2020-07-03', '2020-11-21', 
            '2021-10-28', '2021-11-19', '2021-12-03',
            '2022-03-11', '2022-06-17', '2022-12-02'
        }
        # Counters & Buffer
        start_time = time.time()
        row_counter = 0
        order_counter = 0
        batch_buffer = []
        # CHRONOLOGICAL LOOP
        for current_date in date_range:
            year = current_date.year
            month = current_date.month
            date_str = current_date.strftime('%Y-%m-%d')
            # 1. Context: Active Cities & Expansion
            active_cities = [c for c in cfg.CITIES_CONFIG if c['start_year'] <= year]
            # 2. Volume: Organic Growth (Startup scaling curve)
            growth_factor = (year - 2014) ** 1.85
            daily_orders_target = int(np.random.poisson(3) * growth_factor)
            # 3. Seasonality Adjustments (Peaks)
            if month == 11: daily_orders_target = int(daily_orders_target * 1.6) # Black Friday
            if month == 12: daily_orders_target = int(daily_orders_target * 1.9) # Christmas
            if month == 6:  daily_orders_target = int(daily_orders_target * 1.3) # Mid-year bonus
            if date_str in vat_free_days: daily_orders_target = daily_orders_target * 4 # Boom
            daily_orders_target = max(1, daily_orders_target)
            # Optimization: Cache products for the day per climate
            product_cache = {}
            # TRANSACTIONS LOOP (Baskets) ---
            for _ in range(daily_orders_target):   
                # A. Select Location
                city_data = random.choice(active_cities)
                city_name = city_data['city']
                climate = city_data['climate']
                # B. Get Products
                if climate not in product_cache:
                    prods, weights = eng.get_active_products(year, climate)
                    product_cache[climate] = (prods, weights)
                else:
                    prods, weights = product_cache[climate]
                if not prods: continue
                # Select Driver Product (Main reason for purchase)
                main_product = random.choices(prods, weights=weights, k=1)[0]
                # D. Select/Create Customer (Smart CRM)
                customer, customer_type = eng.get_smart_customer(current_date, city_name, main_product['gender'])
                # E. Transaction Metadata
                tx_id = eng.fake.uuid4()
                marketing_source = eng.get_marketing_source(year, customer_type)
                timestamp = current_date + eng.get_realistic_time_delta()
                payment_method = eng.get_payment_method(year)
                # F. Basket Logic (Cross-Selling)
                basket_size = random.choices([1, 2, 3, 4], weights=[70, 20, 8, 2])[0]
                # ITEMS LOOP
                for k in range(basket_size):
                    # First item is the driver, others are random impulse buys
                    product = main_product if k == 0 else random.choices(prods, weights=weights, k=1)[0]
                    # Theoretical Margins: Clothing 60%, Cosmetics 70%
                    margin_pct = 0.60 if product['cat'] == 'Clothing' else 0.70
                    # Base Price Calculation 
                    base_price_raw = random.uniform(60000, 160000) if product['cat'] == 'Clothing' else random.uniform(30000, 90000)
                    base_price_inflated = int(base_price_raw * cfg.ANNUAL_INFLATION[year])
                    # Unit Cost (What Karibéa pays)
                    unit_cost = int(base_price_inflated * (1 - margin_pct))
                    # Dynamic Pricing (Discounts)
                    base_p, disc_pct, final_p, campaign_name = eng.calculate_dynamic_pricing(current_date, base_price_inflated)
                    # Override for VAT Free Day
                    if date_str in vat_free_days:
                        disc_pct, campaign_name = 0.19, "VAT Free Day"
                        final_p = int(base_p * 0.81)
                    gross_margin = final_p - unit_cost
                    # Customer Feedback (Status & NLP)
                    # Returns: 5% probability
                    if random.random() < (0.1 if product['cat'] == 'Clothing' else 0.02):
                        status, rating = 'Returned', 1
                    else:
                        status = 'Completed'
                        rating = random.choices([5, 4, 3, 2, 1], weights=[50, 30, 10, 5, 5])[0]
                    review_text = eng.generate_chaotic_review(rating, product['name'], product['cat'])
                    # Update CRM (Only once per order to avoid bias)
                    if k == 0:
                        customer['last_purchase'] = current_date
                        if rating <= 2: customer['satisfaction_score'] -= 30
                    customer['total_spent'] += final_p
                    # Build Row Data
                    row = {
                        'Datetime': timestamp,'Year':year,'Month': month,'Day': timestamp.day,'Day_Name': timestamp.strftime('%A'),
                        'Hour': timestamp.hour,'Transaction_ID':tx_id, 
                        'Customer_ID': customer['id'],'Customer_Name': customer['name'],
                        'Gender': customer['gender'],'Age':random.randint(18, 55),
                        'Customer_Type': customer_type,'Cohort':customer['registration_date'].strftime('%Y-%m'),
                        'City': city_name,'Region':city_data['region'],'Climate': climate,
                        'Marketing_Source': marketing_source,
                        'Category': product['cat'],'Subcategory':product['sub'],'Product':product['name'],
                        'Quantity': 1, 
                        'Unit_Cost':unit_cost,'Base_Price':base_p,'Discount_Pct':round(disc_pct, 2),
                        'Campaign':campaign_name,'Final_Price':final_p,
                        'Total_Sales': final_p,'Gross_Margin':gross_margin,
                        'Payment_Method':payment_method,'Order_Status':status,
                        'Rating':rating,'Review_Text': review_text
                    }
                    batch_buffer.append(row)
                    row_counter +=1
                order_counter +=1
            # Memory Management: Write to disk every 2000 rows
            if len(batch_buffer) >2000:
                writer.writerows(batch_buffer)
                batch_buffer=[]
            # Progress Log (Annual)
            if month == 12 and current_date.day == 31:
                elapsed = time.time() - start_time
                print(f"-> Year {year} completed. (Orders: {order_counter:,})")
        # Final Flush
        if batch_buffer:
            writer.writerows(batch_buffer)

    print(f"Total Orders Generated:{order_counter:,}")
    print(f"Total Data Rows (Items):{row_counter:,}")
    print(f"File Saved:{OUTPUT_FILE}")
if __name__ == "__main__":
    run_simulation()