from crewai import Agent
from tools.rag_tool import RagTool

def create_rag_agent():
    return Agent(
        role="Especialista em Memória",
        goal="Recuperar conhecimento relevante",
        backstory="Especialista em RAG",
        verbose=True,
        llm="ollama/granite3-dense:2b",
        tools=[RagTool()]
    )