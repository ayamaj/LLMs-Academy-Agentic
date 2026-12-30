"""Étapes 6, 7 et 8 : Retrieval + Context Augmentation + Answer Generation."""
import re
import sys

from dotenv import load_dotenv
from groq import Groq

from src.indexer import embed_texts, get_collection

load_dotenv()  # lit GROQ_API_KEY depuis le fichier .env

LLM_MODEL = "openai/gpt-oss-120b"
TOP_K = 5
NO_ANSWER = "Je n'ai pas assez d'informations dans les documents pour répondre à cette question."

SYSTEM_PROMPT = f"""Tu es LLMs Academy, un assistant qui répond aux questions sur les grands modèles de langage.
Règles :
- Réponds uniquement à partir du contexte fourni, jamais avec tes connaissances personnelles.
- Cite les extraits utilisés avec seulement leur numéro entre crochets, par exemple [1] ou [2][3].
- Si le contexte contient seulement une partie de la réponse, donne cette partie et précise ce qui manque.
- Si le contexte ne contient aucune information utile, réponds exactement : "{NO_ANSWER}"
- Réponds dans la langue de la question, de façon claire et concise."""

PROMPT_TEMPLATE = """Contexte (extraits des documents) :
{context}

Question : {question}"""


def retrieve(question, k=TOP_K):
    """Étape 6 : vectorise la question et renvoie les k chunks les plus proches."""
    res = get_collection().query(
        query_embeddings=embed_texts([question], prefix="query: "),
        n_results=k,
    )
    return [
        {"text": text, "source": meta["source"], "page": meta["page"], "distance": round(dist, 3)}
        for text, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0])
    ]


def build_prompt(question, chunks):
    """Étape 7 : construit le prompt avec la question et les chunks numérotés."""
    context = "\n\n".join(
        f"[{i}] (source : {c['source']}, page {c['page']})\n{c['text']}"
        for i, c in enumerate(chunks, start=1)
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": PROMPT_TEMPLATE.format(context=context, question=question)},
    ]


def generate_answer(question, k=TOP_K):
    """Étape 8 : génère la réponse avec le LLM et garde seulement les sources citées."""
    chunks = retrieve(question, k)
    response = Groq().chat.completions.create(
        model=LLM_MODEL,
        messages=build_prompt(question, chunks),
        temperature=0,
    )
    answer = response.choices[0].message.content.strip()
    # Le modèle écrit parfois 【1】 ou [1†L1-L2] : on remet la forme simple [1]
    answer = answer.replace("【", "[").replace("】", "]")
    answer = re.sub(r"\[(\d+)†[^\]]*\]", r"[\1]", answer)

    # Numéros cités dans la réponse, ex. [1], [2][3] ou [1, 4]
    cited = {int(n) for group in re.findall(r"\[([\d,\s]+)\]", answer) for n in re.findall(r"\d+", group)}
    sources = [{**chunks[n - 1], "num": n} for n in sorted(cited) if 1 <= n <= len(chunks)]
    return {"answer": answer, "sources": sources, "chunks": chunks}


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Qui a fondé DeepSeek ?"
    result = generate_answer(question)

    print(f"Question : {question}\n")
    print(f"=== Top-{TOP_K} chunks récupérés ===")
    for i, c in enumerate(result["chunks"], start=1):
        print(f"[{i}] {c['source']} - page {c['page']} (distance {c['distance']})")
        print(f"    {c['text'][:150]}...")

    print("\n=== Réponse ===")
    print(result["answer"])
    print("\n=== Sources ===")
    for s in result["sources"]:
        print(f"[{s['num']}] {s['source']}, page {s['page']}")
    if not result["sources"]:
        print("(aucune source)")
