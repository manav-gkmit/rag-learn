from src.llmcore.shared import get_client
from src.helpers.config import settings
from src.llmcore.retrieval.retrieve import retrieve_data


def generate_response(query: str):

    retrieved_chunks = retrieve_data(query)

    document = "\n\n".join(retrieved_chunks)

    client = get_client()

    prompt = f"""
        DOCUMENT:
        {document}

        QUESTION:
        {query}

    INSTRUCTIONS:
    Answer the user's QUESTION using the DOCUMENT text above.
    Keep your answer grounded in the facts of the DOCUMENT.
    If the DOCUMENT doesn't contain the facts to answer the QUESTION, return {{"answer": "I am sorry, but I cannot answer your question based on the provided document."}}
    """

    response = client.models.generate_content(
        model=settings.GEN_MODEL, contents=[prompt]
    )

    return response.text
