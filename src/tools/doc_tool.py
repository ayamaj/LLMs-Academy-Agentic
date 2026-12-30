"""Outil Documents : le retriever du projet RAG_1 transformé en outil LangChain."""
import sys

from langchain_core.tools import tool

from src.rag import retrieve


@tool(response_format="content_and_artifact")
def search_documents(query: str):
    """Recherche dans le corpus de documents PDF (articles Wikipédia) sur les grands modèles de langage.

    À utiliser pour l'histoire, le fonctionnement, les concepts et les caractéristiques de
    ChatGPT, Claude, Gemini, DeepSeek et des LLMs en général.
    Renvoie des extraits, chacun avec son document source et sa page.

    Args:
        query: la question ou les mots-clés à rechercher, en français.
    """
    if not query.strip():
        return "Erreur : la requête est vide.", []
    try:
        chunks = retrieve(query)
    except Exception as e:
        return f"Erreur pendant la recherche dans les documents : {e}", []
    if not chunks:
        return "Aucun extrait trouvé dans les documents.", []

    # content = texte lu par le LLM ; artifact = chunks complets gardés pour les sources et la traçabilité
    content = "\n\n".join(
        f"[{i}] (source : {c['source']}, page {c['page']})\n{c['text']}"
        for i, c in enumerate(chunks, start=1)
    )
    return content, chunks


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Qui a fondé DeepSeek ?"
    print(f"Outil : {search_documents.name}")
    print(f"Arguments : {search_documents.args}\n")

    # Appel au même format que celui d'un agent
    message = search_documents.invoke(
        {"name": "search_documents", "args": {"query": question}, "id": "test", "type": "tool_call"}
    )
    print(f"Question : {question}")
    for i, c in enumerate(message.artifact, start=1):
        print(f"[{i}] {c['source']}, page {c['page']} (distance {c['distance']})")
    print(f"\n=== Texte envoyé au LLM (début) ===\n{message.content[:600]}")
