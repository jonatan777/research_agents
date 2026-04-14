from crewai import Agent

def create_writer():
    return Agent(
        role="Redator Técnico",
        goal="Gerar respostas claras com citações em pt-br",
        backstory="Especialista em síntese de conhecimento",
        verbose=True,
        llm="ollama/granite3-dense:2b",
    )