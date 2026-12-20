import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

#load env variables
load_dotenv(verbose=True,override=True)

database_url = os.getenv("database_url","postgresql+psycopg://gregnelson@localhost:5432/market_intelligence")

if not database_url:
    raise RuntimeError("database url is missing from .env")

#Engine creation
engine = create_engine(
    database_url,
    pool_pre_ping=True
)

def test_connection():

    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("""
                select
                    current_database(),
                    current_user,
                    version();
                """)
            )
            database, user, version = result.fetchone()
    
        print("successfully connected!")
        print(f"database:{database}")
        print(f"user:{user}")
        print(f"version:{version}")

    except Exception as error:
        print(f"database connection failed: {error}")
        raise

if __name__ == "__main__":
    test_connection()
            