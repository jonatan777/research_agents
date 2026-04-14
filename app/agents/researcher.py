from crewai import Agent
from tools.web_search import WebSearchTool

def create_researcher():
    return Agent(
        role="Pesquisador Web",
        goal="Buscar informações atualizadas e confiáveis",
        backstory="Especialista em encontrar dados relevantes na internet",
        verbose=True,
        allow_delegation=False,
        tools=[WebSearchTool()],
        llm="ollama/granite3-dense:2b",
    )