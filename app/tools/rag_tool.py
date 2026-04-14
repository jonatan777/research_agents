from crewai.tools import BaseTool
from tools.vector_store import get_vector_store

class RagTool(BaseTool):
    name: str = "Busca Vetorial"
    description: str = "Busca informações no banco vetorial"

    def _run(self, query: str) -> str:
        vs = get_vector_store()
        docs = vs.similarity_search(query, k=3)

        return "\n\n".join([doc.page_content for doc in docs])