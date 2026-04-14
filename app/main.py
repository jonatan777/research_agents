from agents.crew import create_crew

def main():
    print("\n🔎 Sistema de Pesquisa Multi-Agente\n")

    while True:
        query = input("Digite um tema (ou 'sair'): ")

        if query.lower() == "sair":
            break

        crew = create_crew(query)

        print("\n⚙️ Executando agentes...\n")

        result = crew.kickoff()

        print("\n📊 RESULTADO FINAL:\n")
        print(result)
        print("\n" + "="*50 + "\n")

if __name__ == "__main__":
    main()