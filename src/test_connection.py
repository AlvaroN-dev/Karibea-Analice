from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql://postgres:PIkPGkXLrZhotzUHFOTdrNRlleWNRrrd@switchback.proxy.rlwy.net:46959/railway",
    pool_pre_ping=True
)

with engine.connect() as conn:
    result = conn.execute(text("SELECT 1"))
    print("Conexión exitosa:", result.scalar())
