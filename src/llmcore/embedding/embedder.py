from src.llmcore.ingestion.processing import chunker
from src.llmcore.shared import get_client
from src.helpers.db import get_db_connection
from src.helpers.config import settings
from src.llmcore.ingestion.ingestion import file_, file_path
from google.genai import types


def store_data(chunks, embeddings):
    conn = get_db_connection()
    with conn.cursor() as cur:
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            clean_chunk = chunk.replace("\x00", "")
            cur.execute(
                "INSERT INTO documents (chunk, chunk_id, embedding) VALUES (%s, %s, %s)",
                (clean_chunk, i, embedding),
            )
    conn.commit()
    conn.close()
