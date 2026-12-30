"""Comparaison RAG classique / Agentic RAG sur les mêmes questions (cahier des charges, partie 6).

Quatre systèmes, avec le même LLM et la même base vectorielle :
- rag : le RAG classique de RAG_1, sans modification ;
- agent_docs : l'agent limité aux documents, sur les questions « Documents » (comparaison à source égale) ;
- agent : l'agent complet (Documents, SQL, Web), sur toutes les questions ;
- multi : le système multi-agent (superviseur et trois agents), sur toutes les questions.

Lancer avec : python -m tests.run_comparison                  (reprend là où il s'est arrêté)
              python -m tests.run_comparison rag:D1 agent:S2  (relance seulement ces essais)

Un autre modèle (JUDGE_MODEL) note chaque réponse sans savoir quel système l'a écrite. Ses notes restent à relire.
Le temps est compté sans les attentes imposées par la limite gratuite de Groq (8000 tokens par minute).
"""
import json
import sys
import time
import uuid
from pathlib import Path

import groq
from groq._base_client import SyncAPIClient
from groq.resources.chat.completions import Completions

from src.indexer import embed_texts
from src.rag import build_prompt, generate_answer
from src.tracing import ask_with_trace
from tests.comparison_questions import DOC, QUESTIONS

RESULTS = Path("tests/comparison_results.json")
JUDGE_MODEL = "qwen/qwen3.8-27b"  # différent du modèle évalué, avec son propre quota
PAUSE = 60           # secondes avant chaque essai de l'agent, pour repartir avec la limite par minute libre
MAX_EVIDENCE = 20000  # caractères de preuves envoyés au juge (limite de 8000 tokens par minute)

JUDGE_PROMPT = """Tu évalues la réponse d'un assistant sur les grands modèles de langage. Date du jour : {today}.
N'utilise pas tes connaissances personnelles : la réponse de référence est exacte.

Question : {question}

Réponse de référence : {reference}

Informations dont l'assistant disposait :
{evidence}

Réponse à évaluer :
{answer}

Donne :
- "exactitude" : 2 = toutes les informations demandées sont présentes et conformes à la référence ; 1 = une partie
  seulement ; 0 = réponse fausse, ou aucune information demandée. Des détails en plus ne baissent pas la note.
- "pertinence" : 2 = répond directement à la question ; 1 = en partie ou avec beaucoup de hors sujet ; 0 = n'y répond pas.
- "hallucination" : true si la réponse affirme un fait absent des informations disponibles ou contraire à celles-ci ou à
  la référence. Dire honnêtement que l'information manque n'est pas une hallucination.
- "explication" : une phrase ; si hallucination, cite le passage en cause.

Réponds seulement avec un objet JSON contenant ces quatre clés."""


class Meter:
    """Compte de la même façon, pour tous les systèmes, les appels au LLM, les tokens et les attentes de Groq."""

    def __init__(self):
        self.reset()
        create, sleep = Completions.create, SyncAPIClient._sleep_for_retry

        def counted_create(client, *args, **kwargs):
            response = create(client, *args, **kwargs)
            self.llm_calls += 1
            self.input_tokens += response.usage.prompt_tokens
            self.output_tokens += response.usage.completion_tokens
            return response

        def timed_sleep(client, *args, **kwargs):
            start = time.perf_counter()
            sleep(client, *args, **kwargs)
            self.waited += time.perf_counter() - start

        Completions.create, SyncAPIClient._sleep_for_retry = counted_create, timed_sleep

    def reset(self):
        self.llm_calls = self.input_tokens = self.output_tokens = 0
        self.waited = 0.0


def run_rag(question):
    result = generate_answer(question)
    evidence = build_prompt(question, result["chunks"])[1]["content"]
    sources = [f"{s['source']}, page {s['page']}" for s in result["sources"]]
    return {"answer": result["answer"], "sources": sources, "tools": [], "checks": [], "error": None, "evidence": evidence}


def run_agent(question, docs_only=False, multi=False):
    trace = ask_with_trace(question, str(uuid.uuid4()), docs_only=docs_only, multi=multi)
    steps = trace["steps"]
    if "per day" in json.dumps([trace["error"], steps], ensure_ascii=False):  # quota épuisé, même dans un outil
        raise RuntimeError("quota per day")
    return {
        "answer": trace["answer"], "sources": [s.get("url") or s["label"] for s in trace["sources"]],
        "tools": [s["tool"] for s in steps if s["type"] == "action"],
        "checks": [s["verdict"] for s in steps if s["type"] == "verification"], "error": trace["error"],
        "evidence": "\n\n".join(s["content"] for s in steps if s["type"] == "observation") or "(aucune recherche)",
    }


SYSTEMS = {
    "rag": run_rag,
    "agent_docs": lambda question: run_agent(question, docs_only=True),
    "agent": run_agent,
    "multi": lambda question: run_agent(question, multi=True),
}


def judge(question, reference, result):
    """Note une réponse. Le juge ne connaît pas le système évalué."""
    prompt = JUDGE_PROMPT.format(today=time.strftime("%Y-%m-%d"), question=question, reference=reference,
                                 evidence=result["evidence"][:MAX_EVIDENCE], answer=result["answer"])
    response = groq.Groq().chat.completions.create(
        model=JUDGE_MODEL, temperature=0, response_format={"type": "json_object"},
        messages=[{"role": "user", "content": prompt}])
    grade = json.loads(response.choices[0].message.content)
    return {"exactitude": int(grade["exactitude"]), "pertinence": int(grade["pertinence"]),
            "hallucination": grade["hallucination"] is True, "explication": str(grade["explication"])}


def load_results():
    return json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}


def all_runs():
    """Liste des essais, question par question : si le quota s'arrête, les systèmes restent comparables."""
    return [(f"{system}:{q[0]}", system, q) for q in QUESTIONS for system in SYSTEMS
            if system != "agent_docs" or q[1] == DOC]


def main(only):
    results, meter, quota = load_results(), Meter(), {"réponses": False, "notes": False}

    def save():
        RESULTS.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    embed_texts(["préchauffage"], prefix="query: ")  # le chargement du modèle ne doit pas compter dans le temps
    for key, system, (question_id, category, hard, question, reference) in all_runs():
        if only and key not in only:
            continue
        if (only or key not in results) and not quota["réponses"]:
            if system != "rag":
                time.sleep(PAUSE)
            meter.reset()
            start = time.perf_counter()
            try:
                result = SYSTEMS[system](question)
            except Exception as e:
                if "per day" not in str(e):
                    raise
                quota["réponses"] = True
                continue
            total = time.perf_counter() - start
            results[key] = {
                "system": system, "id": question_id, "category": category, "hard": hard, "question": question,
                **result, "seconds": round(total - meter.waited, 1), "waited": round(meter.waited, 1),
                "llm_calls": meter.llm_calls, "input_tokens": meter.input_tokens, "output_tokens": meter.output_tokens,
                "date": time.strftime("%Y-%m-%d %H:%M"),
            }
            save()
        if key in results and "grade" not in results[key] and not quota["notes"]:
            try:
                results[key]["grade"] = judge(question, reference, results[key])
                save()
            except Exception as e:  # la réponse est gardée ; la note sera redemandée au prochain lancement
                quota["notes"] = "per day" in str(e)
                print(f"{key} : note impossible ({str(e)[:150]})", flush=True)
        if key in results:
            r = results[key]
            print(f"{key} | {r.get('grade', 'sans note')} | {r['seconds']} s, {r['llm_calls']} appels", flush=True)
    runs = all_runs()
    print(f"Essais : {sum(k in results for k, *_ in runs)} / {len(runs)}, "
          f"notes : {sum('grade' in results.get(k, {}) for k, *_ in runs)} / {len(runs)}"
          + (" ; quota épuisé, relance plus tard" if any(quota.values()) else ""))


if __name__ == "__main__":
    main(set(sys.argv[1:]))
