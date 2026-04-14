from crewai.tools import BaseTool
import requests
from bs4 import BeautifulSoup

class WebSearchTool(BaseTool):
    name: str = "Busca Web"
    description: str = "Busca informações atualizadas na internet"

    def _run(self, query: str) -> str:
        url = f"https://duckduckgo.com/html/?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        results = []

        for result in soup.select(".result__body")[:5]:
            title = result.select_one(".result__title").text.strip()
            link = result.select_one("a")["href"]
            snippet = result.select_one(".result__snippet").text.strip()

            results.append(f"{title}\n{link}\n{snippet}")

        return "\n\n".join(results)