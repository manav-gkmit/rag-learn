from src.llmcore.embedding.embedder import store_data
from src.llmcore.generation.generation import generate_response
from src.helpers.db import create_table_if_not_exists
from src.llmcore.ingestion.processing import chunker
from src.llmcore.shared import get_client
from src.helpers.config import settings
from google.genai import types
from src.llmcore.ingestion.ingestion import file_, file_path


if __name__ == "__main__":

    create_table_if_not_exists()

    chunks = chunker(file_path=file_path, file_name=file_)

    client = get_client()

    result = client.models.embed_content(
        model=settings.EMBEDDING_MODEL,
        contents=chunks,
        config=types.EmbedContentConfig(
            task_type=settings.TASK_TYPE, output_dimensionality=768
        ),
    )
    embeddings = [list(map(float, e.values)) for e in result.embeddings]  # type: ignore

    store_data(chunks, embeddings)

    query = input("Enter your user query:\t")
    response_text = generate_response(query)

    print(f"Query: {query}")
    print("\nGenerated Response:")
    print(response_text)
