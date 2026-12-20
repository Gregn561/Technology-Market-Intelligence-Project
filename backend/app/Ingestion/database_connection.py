import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

#load env variables
load_dotenv(verbose=True,)

database_url = os.getenv("database_url")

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
    except:
        print("placeholder")
            