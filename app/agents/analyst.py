from crewai import Agent

def create_analyst():
    return Agent(
        role="Analista de Dados",
        goal="Filtrar e estruturar dados relevantes",
        backstory="Especialista em análise crítica de informação",
        verbose=True,
        llm="ollama/granite3-dense:2b",
    )