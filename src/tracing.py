"""Traçabilité : actions, observations, vérifications, sources, temps, tokens et nombre d'appels au LLM."""
import json
import re
import time
from datetime import datetime
from pathlib import Path

from langchain_core.callbacks import BaseCallbackHandler

from src.agent import ask, current_turn
from src.multi_agent import SUPERVISOR, ask_multi

LOG_FILE = Path("logs/traces.jsonl")  # une ligne JSON par question


class UsageCounter(BaseCallbackHandler):
    """Compte tous les appels au LLM : agent, vérification et génération SQL."""

    def __init__(self):
        self.llm_calls = self.input_tokens = self.output_tokens = 0

    def on_chat_model_start(self, *args, **kwargs):
        self.llm_calls += 1

    def on_llm_end(self, response, **kwargs):
        usage = getattr(response.generations[0][0].message, "usage_metadata", None) or {}
        self.input_tokens += usage.get("input_tokens", 0)
        self.output_tokens += usage.get("output_tokens", 0)


def clean_answer(text):
    """Le modèle écrit parfois 【source】 et des espaces ou tirets spéciaux : on remet des caractères simples."""
    text = text.replace("【", " (").replace("】", ")").replace("\u2011", "-")
    text = re.sub(r"[\u202f\u00a0]", " ", text)
    return re.sub(r" {2,}\(", " (", text)


def build_steps(messages, reflections):
    """Transforme les messages de l'agent en une liste d'étapes lisibles."""
    steps, checks = [], iter(reflections)
    for m in messages:
        if m.type == "ai" and m.tool_calls:
            for call in m.tool_calls:
                steps.append({"type": "action", "tool": call["name"], "input": call["args"]})
        elif m.type == "ai" and m.name == SUPERVISOR:  # architecture multi-agent : tâches confiées
            steps.append({"type": "delegation", "assignments": m.additional_kwargs["assignments"]})
        elif m.type == "ai" and "task" in m.additional_kwargs:  # architecture multi-agent : rapport d'un agent
            steps.append({"type": "report", "agent": m.name, "content": m.content})
        elif m.type == "tool":
            steps.append({"type": "observation", "tool": m.name, "content": m.content, "data": m.artifact})
        elif m.type == "human":  # retour envoyé à l'agent par la vérification
            steps.append({"type": "verification", **next(checks)})
    steps += [{"type": "verification", **check} for check in checks]
    return steps


def cited_sources(answer, messages):
    """Garde seulement les sources réellement renvoyées par les outils ET citées dans la réponse."""
    urls = {u.rstrip(".,;:") for u in re.findall(r"https?://[^\s)\]>,]+", answer)}
    sources = []
    for m in messages:
        if m.type != "tool" or not m.artifact:
            continue
        if m.name == "search_documents":
            for c in m.artifact:
                # Numéros de page écrits après le nom du document, ex. « DeepSeek.pdf, page 1 »
                after = re.findall(re.escape(c["source"]) + r"([^)]{0,30})", answer)
                if any(str(c["page"]) in re.findall(r"\d+", text) for text in after):
                    sources.append({"type": "document", "label": f"{c['source']}, page {c['page']}"})
        elif m.name == "query_database" and "base sql" in answer.lower():
            sources.append({"type": "sql", "label": f"Base SQL, tables {', '.join(m.artifact.get('tables', []))}"})
        elif m.name == "search_web":
            for r in m.artifact:
                if r["url"].rstrip(".,;:") in urls:
                    sources.append({"type": "web", "label": r["title"], "url": r["url"], "date": r["date"]})
    return [s for i, s in enumerate(sources) if s not in sources[:i]]  # sans doublons


def ask_with_trace(question, thread_id="default", docs_only=False, multi=False):
    """Pose la question à l'agent (ou au système multi-agent si multi=True), mesure l'exécution et enregistre la trace dans le journal."""
    usage, start = UsageCounter(), time.perf_counter()
    if multi:
        state = ask_multi(question, thread_id, callbacks=[usage])
    else:
        state = ask(question, thread_id, callbacks=[usage], docs_only=docs_only)
    seconds = time.perf_counter() - start

    _, messages = current_turn(state)
    answer = clean_answer(messages[-1].content)
    trace = {
        "date": datetime.now().isoformat(timespec="seconds"),
        "thread_id": thread_id,
        "architecture": "multi-agent" if multi else "agent unique",
        "question": question,
        "answer": answer,
        "sources": cited_sources(answer, messages),
        "steps": build_steps(messages, state["reflections"]),
        "verdict": state["reflections"][-1]["verdict"] if state["reflections"] else None,
        "error": messages[-1].additional_kwargs.get("error"),
        "seconds": round(seconds, 1),
        "llm_calls": usage.llm_calls,
        "input_tokens": usage.input_tokens,
        "output_tokens": usage.output_tokens,
    }
    LOG_FILE.parent.mkdir(exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(trace, ensure_ascii=False) + "\n")
    return trace
