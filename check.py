import os
import psycopg
import pypdf
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
db_url = os.getenv("DATABASE_URL")
file_path = "data/Zbirnyk Bridshchyna-kraj_#15_2024_site..pdf"

if not api_key or not db_url:
    raise SystemExit("Missing GEMINI_API_KEY or DATABASE_URL in .env")

with psycopg.connect(db_url) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT extname FROM pg_extension")
        rows = cur.fetchall()
        print(rows)

with pypdf.PdfReader(file_path) as reader:
    page = reader.pages[65]
    result_text = page.extract_text()
    print(result_text[:300])

    with genai.Client(api_key=api_key) as client:
        result = client.models.embed_content(
            model='gemini-embedding-001',
            contents=['hello'],
            config=types.EmbedContentConfig(output_dimensionality=768),
        )
        print(len(result.embeddings[0].values))

        result = client.models.count_tokens(
            model="gemini-3.5-flash-lite",
            contents=result_text[:1000],
        )
        print(result.total_tokens)