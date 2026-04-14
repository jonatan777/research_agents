from crewai import Crew, Task

from agents.researcher import create_researcher
from agents.analyst import create_analyst
from agents.rag_agent import create_rag_agent
from agents.writer import create_writer

# from services.ollama_llm import get_llm

def create_crew(query):
   # llm = get_llm()

    researcher = create_researcher()
    analyst = create_analyst()
    rag_agent = create_rag_agent()
    writer = create_writer()

    task1 = Task(
        description=f"Pesquisar sobre: {query}",
        agent=researcher,
        expected_output="Lista de fontes com links e resumos"
    )

    task2 = Task(
        description="Analisar e filtrar dados relevantes",
        agent=analyst,
        expected_output="Resumo estruturado"
    )

    task3 = Task(
        description="Armazenar conhecimento no banco vetorial",
        agent=rag_agent,
        expected_output="Dados vetorizados"
    )

    task4 = Task(
        description="Gerar resposta final com citações",
        agent=writer,
        expected_output="Resposta clara com fontes"
    )

    crew = Crew(
        agents=[researcher, analyst, rag_agent, writer],
        tasks=[task1, task2, task3, task4],
        verbose=True
    )

    return crew