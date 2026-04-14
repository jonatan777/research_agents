from langchain_community.chat_models import ChatOllama
from app.config.settings import settings

def get_llm():
    return ChatOllama(
        model=settings.OLLAMA_MODEL,
        base_url=settings.OLLAMA_BASE_URL,
        temperature=0.3
    )