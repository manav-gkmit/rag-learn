from src.llmcore.shared import get_client
from src.helpers.db import get_db_connection
from src.helpers.config import settings
from google.genai import types


def retrieve_data(query: str, top_k: int = 5):
    client = get_client()

    result = client.models.embed_content(
        model=settings.EMBEDDING_MODEL,
        contents=[query],
        config=types.EmbedContentConfig(
            task_type=settings.TASK_TYPE,
            output_dimensionality=768,
        ),
    )

    query_embedding = list(map(float, result.embeddings[0].values))  # type: ignore

    conn = get_db_connection()
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT chunk
            FROM documents
            ORDER BY embedding <=> %s::vector
            LIMIT %s
            """,
            (query_embedding, top_k),
        )
        results = [row[0] for row in cur.fetchall()]

    conn.close()
    return results
