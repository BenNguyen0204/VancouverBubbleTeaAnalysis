"""Create the PostgreSQL database defined in .env if it doesn't exist."""
import os
import sys
from urllib.parse import urlparse, unquote

import psycopg2
from dotenv import load_dotenv

load_dotenv()
database_url = os.getenv("DATABASE_URL")
if not database_url:
    sys.exit("DATABASE_URL not found. Copy .env.example to .env and fill in your password.")

url = urlparse(database_url)
db_name = url.path.lstrip("/")

# Connect to the default "postgres" database to create the new one
try:
    conn = psycopg2.connect(
        host=url.hostname,
        port=url.port or 5432,
        user=url.username,
        password=unquote(url.password or ""),
        dbname="postgres",
    )
except psycopg2.OperationalError as e:
    sys.exit(f"Could not connect to PostgreSQL. Is it running and is the password correct?\n{e}")

conn.autocommit = True  # CREATE DATABASE cannot run inside a transaction

with conn.cursor() as cur:
    cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (db_name,))
    if cur.fetchone():
        print(f"Database '{db_name}' already exists.")
    else:
        cur.execute(f'CREATE DATABASE "{db_name}"')
        print(f"Created database '{db_name}'.")

conn.close()