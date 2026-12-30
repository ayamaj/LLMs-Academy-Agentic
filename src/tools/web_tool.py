"""Outil Web : recherche sur Internet avec Tavily (ddgs en secours), avec les sources et la date de consultation."""
import sys
from datetime import date

from ddgs import DDGS
from ddgs.exceptions import DDGSException
from dotenv import load_dotenv
from langchain_core.tools import tool
from tavily import TavilyClient

load_dotenv()  # lit TAVILY_API_KEY depuis le fichier .env

MAX_RESULTS = 5
TIMEOUT = 10  # secondes


def search_tavily(query):
    """Moteur principal."""
    response = TavilyClient().search(query, search_depth="basic", max_results=MAX_RESULTS, timeout=TIMEOUT)
    return [{"title": r["title"], "url": r["url"], "text": r["content"]} for r in response["results"]]


def search_ddgs(query):
    """Moteur de secours, gratuit et sans clé."""
    try:
        results = DDGS(timeout=TIMEOUT).text(query, region="fr-fr", max_results=MAX_RESULTS)
    except DDGSException as e:
        if "no results" in str(e).lower():  # ddgs lève une exception quand il n'y a aucun résultat
            return []
        raise
    return [{"title": r["title"], "url": r["href"], "text": r["body"]} for r in results]


def web_search(query):
    """Renvoie une liste de {title, url, text, engine, date} ; liste vide si aucun résultat."""
    try:
        engine, results = "tavily", search_tavily(query)
    except Exception:  # clé absente, quota dépassé, panne réseau...
        engine, results = "ddgs", search_ddgs(query)
    return [{**r, "engine": engine, "date": str(date.today())} for r in results]


@tool(response_format="content_and_artifact")
def search_web(query: str):
    """Recherche sur le Web des informations externes et actualisées.

    À utiliser pour l'actualité récente ou pour une information absente des documents et de la base SQL.
    Renvoie des extraits de pages, chacun avec son titre, son URL et la date de consultation.

    Args:
        query: quelques mots-clés précis, comme dans un moteur de recherche.
    """
    if not query.strip():
        return "Erreur : la requête est vide.", []
    try:
        results = web_search(query)
    except Exception as e:
        return f"Erreur pendant la recherche Web : {e}", []
    if not results:
        return "Aucun résultat trouvé sur le Web.", []

    content = "\n\n".join(
        f"[{i}] {r['title']} (source : {r['url']}, consulté le {r['date']})\n{r['text']}"
        for i, r in enumerate(results, start=1)
    )
    return content, results


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "dernières actualités Mistral AI"
    print(f"Recherche : {query}\n")
    print(search_web.invoke({"query": query}))
