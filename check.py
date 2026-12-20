import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
db_url = os.getenv("DATABASE_URL")

if not api_key or not db_url:
    raise SystemExit("Missing GEMINI_API_KEY or DATABASE_URL in .env")

with psycopg.connect(db_url) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT extname FROM pg_extension")
        rows = cur.fetchall()
        print(rows)