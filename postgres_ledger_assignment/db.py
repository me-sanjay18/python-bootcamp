import os
import psycopg
from dotenv import load_dotenv

# Load DATABASE_URL from .env (never hardcode credentials in code)
load_dotenv()


def get_conn():
    database_url = os.getenv("DATABASE_URL")
    return psycopg.connect(database_url)
