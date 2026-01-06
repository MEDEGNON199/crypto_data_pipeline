from sqlalchemy import create_engine, text

def load_to_db(crypto_data):
    engine = create_engine("postgresql+psycopg2://postgres:0000@localhost:5432/crypto_db")

    query = text("""
    INSERT INTO crypto_prices (crypto, price_usd, date)
    VALUES (:crypto, :price_usd, :date)
    ON CONFLICT (crypto, date)
    DO UPDATE SET
        price_usd = EXCLUDED.price_usd
    """)

    with engine.begin() as conn:
        conn.execute(query, crypto_data)
