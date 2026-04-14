from langchain_community.vectorstores import PGVector
from services.embedding import get_embedding
from config.settings import settings

def get_vector_store():
    connection_string = (
        f"postgresql+psycopg2://{settings.POSTGRES_USER}:"
        f"{settings.POSTGRES_PASSWORD}@{settings.POSTGRES_HOST}:"
        f"{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
    )

    return PGVector(
        connection_string=connection_string,
        embedding_function=get_embedding(),
        collection_name="research_docs"
    )