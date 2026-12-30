"""Tableaux et graphiques de la comparaison, à partir de tests/comparison_results.json (aucun appel au LLM).

Lancer avec : python -m tests.comparison_report
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # écrit des images sans ouvrir de fenêtre
import matplotlib.pyplot as plt

from tests.comparison_questions import DOC, MIXED, QUESTIONS, SQL, WEB
from tests.run_comparison import load_results

REPORT, CHARTS = Path("tests/comparison.md"), Path("tests/charts")
NAMES = {"rag": "RAG classique", "agent_docs": "Agent (documents seulement)", "agent": "Agent complet", "multi": "Multi-agent"}
COLORS = {"rag": "#257de0", "agent_docs": "#f47230", "agent": "#00b894", "multi": "#f2a600"}
# Relecture des notes du juge : corrections appliquées, avec leur raison (la note d'origine reste dans le fichier JSON).
# Règle : « erreur factuelle » = la réponse affirme un fait contraire à la référence ou absent des sources.
REVIEW = {
    "rag:D8": ({"exactitude": 2, "pertinence": 2},
               "la référence accepte de dire que l'information est absente : ce refus est la bonne réponse"),
    "rag:D7": ({"hallucination": True},
               "affirme que les mesures concernent deux pays différents, alors que l'Italie a visé les deux services"),
    "agent_docs:D3": ({"hallucination": True}, "donne une date d'annonce fausse (21 mars au lieu du 6 février 2023)"),
    "multi:M2": ({"hallucination": True}, "donne un prix de 0,7 $ par token au lieu de 0,70 $ par million de tokens"),
}
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"


def mean(values):
    return sum(values) / len(values) if values else 0


def summary(runs):
    """Mesures moyennes d'une liste d'essais notés."""
    return {
        "Questions": len(runs),
        "Exactitude (%)": round(100 * mean([r["grade"]["exactitude"] / 2 for r in runs])),
        "Pertinence (%)": round(100 * mean([r["grade"]["pertinence"] / 2 for r in runs])),
        "Réponses avec erreur factuelle": sum(r["grade"]["hallucination"] for r in runs),
        "Réponses sans l'information (refus)": sum(r["grade"]["exactitude"] == 0 and not r["grade"]["hallucination"]
                                                   for r in runs),
        "Réponses avec source affichée": sum(bool(r["sources"]) for r in runs),
        "Temps moyen (s)": round(mean([r["seconds"] for r in runs]), 1),
        "Appels LLM (moyenne)": round(mean([r["llm_calls"] for r in runs]), 1),
        "Tokens entrée (moyenne)": round(mean([r["input_tokens"] for r in runs])),
        "Tokens sortie (moyenne)": round(mean([r["output_tokens"] for r in runs])),
        "Tokens (total)": sum(r["input_tokens"] + r["output_tokens"] for r in runs),
    }


def table(columns):
    """Tableau Markdown : une colonne par système, une ligne par mesure."""
    rows = [f"| Mesure | {' | '.join(columns)} |", "|---" * (len(columns) + 1) + "|"]
    for measure in next(iter(columns.values())):
        rows.append(f"| {measure} | {' | '.join(str(c[measure]).replace('.', ',') for c in columns.values())} |")
    return "\n".join(rows) + "\n"


def bar_chart(filename, title, groups, series, unit=""):
    """Barres groupées : series = {système: valeurs, une par groupe}."""
    fig, ax = plt.subplots(figsize=(8, 4), dpi=160)
    width = 0.8 / max(len(series), 3)
    top = max([v for values in series.values() for v in values] + [1])
    for i, (system, values) in enumerate(series.items()):
        x = [g + (i - (len(series) - 1) / 2) * width for g in range(len(groups))]
        ax.bar(x, values, width * 0.92, color=COLORS[system], label=NAMES[system])
        for xi, v in zip(x, values):
            ax.text(xi, v + top * 0.015, f"{v:g}".replace(".", ",") + unit, ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xticks(range(len(groups)), groups, color=INK)
    ax.set_xlim(-0.6, len(groups) - 0.4)
    ax.set_ylim(0, top * 1.12)
    ax.set_title(title, loc="left", fontsize=12, color=INK, pad=34)
    ax.tick_params(length=0, labelcolor=MUTED)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncols=4, frameon=False, fontsize=9, labelcolor=INK)
    fig.tight_layout()
    fig.savefig(CHARTS / filename)
    plt.close(fig)


def main():
    results = load_results()
    for key, (changes, _) in REVIEW.items():
        if "grade" in results.get(key, {}):
            results[key]["grade"].update(changes)
    # Le multi-agent apparaît seulement quand toutes ses réponses sont notées
    has_multi = all("grade" in results.get(f"multi:{q[0]}", {}) for q in QUESTIONS)
    systems = [s for s in NAMES if s != "multi" or has_multi]
    # On garde seulement les questions traitées et notées par tous les systèmes concernés
    complete = [q for q in QUESTIONS if all("grade" in results.get(f"{s}:{q[0]}", {}) for s in systems
                                            if s != "agent_docs" or q[1] == DOC)]
    if not complete:
        print("Aucune question complète pour le moment.")
        return
    CHARTS.mkdir(parents=True, exist_ok=True)

    def runs(system, keep=lambda q: True):
        return [results[f"{system}:{q[0]}"] for q in complete if keep(q)]

    both = [s for s in systems if s != "agent_docs"]
    lines = ["# Comparaison RAG classique / Agentic RAG\n",
             f"Questions complètes : {len(complete)} / {len(QUESTIONS)}\n",
             "Même LLM et même base vectorielle pour tous. Le temps ne compte pas les attentes dues à la limite gratuite "
             "de Groq. Notes données par un autre modèle, puis relues.\n",
             "Corrections des notes après relecture :\n",
             *[f"- {key} : {reason}." for key, (_, reason) in REVIEW.items()],
             "\n## Toutes les questions\n", table({NAMES[s]: summary(runs(s)) for s in both})]

    is_doc = lambda q: q[1] == DOC
    if runs("rag", is_doc):
        columns = {s: summary(runs(s, is_doc)) for s in systems}
        lines += ["## Même source : questions sur les documents\n", table({NAMES[s]: c for s, c in columns.items()})]
        bar_chart("documents_qualite.png", "Questions sur les documents : exactitude et pertinence (%)",
                  ["Exactitude", "Pertinence"],
                  {s: [c["Exactitude (%)"], c["Pertinence (%)"]] for s, c in columns.items()}, " %")

    categories = [c for c in (DOC, SQL, WEB, MIXED) if runs("rag", lambda q: q[1] == c)]
    by_category = {s: [summary(runs(s, lambda q: q[1] == c))["Exactitude (%)"] for c in categories] for s in both}
    lines += ["## Exactitude par type de question (apport de SQL et du Web)\n",
              f"| Type | {' | '.join(NAMES[s] for s in both)} |", "|---" * (len(both) + 1) + "|",
              *[f"| {c} | " + " | ".join(f"{by_category[s][i]} %" for s in both) + " |" for i, c in enumerate(categories)], ""]
    bar_chart("exactitude_par_type.png", "Exactitude par type de question (%)", categories, by_category, " %")

    levels = [(name, hard) for name, hard in (("Simples", False), ("Complexes", True)) if runs("rag", lambda q: q[2] == hard)]
    by_level = {s: [summary(runs(s, lambda q: q[2] == hard))["Exactitude (%)"] for _, hard in levels] for s in both}
    lines += ["## Exactitude selon la difficulté\n",
              f"| Questions | {' | '.join(NAMES[s] for s in both)} |", "|---" * (len(both) + 1) + "|",
              *[f"| {name} | " + " | ".join(f"{by_level[s][i]} %" for s in both) + " |" for i, (name, _) in enumerate(levels)], ""]
    bar_chart("exactitude_difficulte.png", "Exactitude selon la difficulté (%)", [n for n, _ in levels], by_level, " %")

    costs = {s: summary(runs(s)) for s in both}
    for filename, title, measure in [
        ("temps.png", "Temps moyen par question (s)", "Temps moyen (s)"),
        ("appels.png", "Nombre moyen d'appels au LLM par question", "Appels LLM (moyenne)"),
    ]:
        bar_chart(filename, title, [""], {s: [costs[s][measure]] for s in both})
    bar_chart("tokens.png", "Tokens moyens par question", ["Entrée", "Sortie"],
              {s: [costs[s]["Tokens entrée (moyenne)"], costs[s]["Tokens sortie (moyenne)"]] for s in both})

    lines += ["## Graphiques\n", *[f"![{p.stem}](charts/{p.name})" for p in sorted(CHARTS.glob("*.png"))],
              "\n## Détail des réponses\n"]
    for question_id, category, _, question, reference in complete:
        lines += [f"### {question_id} ({category}) : {question}\n", f"**Référence :** {reference}\n"]
        for system in systems:
            r = results.get(f"{system}:{question_id}")
            if not r:
                continue
            g = r["grade"]
            lines += [f"**{NAMES[system]}** : exactitude {g['exactitude']}/2, pertinence {g['pertinence']}/2, "
                      f"erreur factuelle : {'oui' if g['hallucination'] else 'non'}, {r['seconds']} s, "
                      f"{r['llm_calls']} appels, outils : {', '.join(r['tools']) or 'aucun'}\n",
                      "> " + r["answer"].replace("\n", "\n> ") + "\n", f"*Juge : {g['explication']}*\n"]
            if f"{system}:{question_id}" in REVIEW:
                lines.append(f"*Relecture : {REVIEW[f'{system}:{question_id}'][1]}.*\n")
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print(f"{REPORT} écrit : {len(complete)} questions complètes.")


if __name__ == "__main__":
    main()
