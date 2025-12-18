from google import genai
from src.helpers.config import settings


def get_client():
    client = genai.Client(api_key=settings.GOOGLE_API_KEY)
    return client
