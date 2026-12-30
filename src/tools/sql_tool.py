"""Outil SQL : question en langage naturel -> requête SQL -> résultat, en lecture seule."""
import sqlite3
import sys
import time
from contextlib import closing
from datetime import date
from pathlib import Path

from langchain_core.tools import tool

from src.database import DB_PATH, SCHEMA_FILE
from src.llm import get_llm

MAX_ROWS = 50       # nombre maximum de lignes renvoyées
MAX_SECONDS = 5     # durée maximum d'une requête
MAX_ATTEMPTS = 2    # 1 essai + 1 correction si la requête SQL échoue
IMPOSSIBLE = "IMPOSSIBLE"

SQL_PROMPT = """Tu traduis une question en UNE requête SQL pour SQLite.

Schéma de la base :
{schema}

Règles :
- Écris uniquement une requête SELECT, sans explication et sans balises.
- Utilise des jointures (JOIN) sur les clés étrangères, des filtres (WHERE) et des agrégations (COUNT, AVG, MIN, MAX, GROUP BY) si nécessaire.
- Pour les prix, filtre toujours type_tarif = 'standard', sauf si la question parle de contexte long ou d'heures creuses.
- Affiche les noms (entreprise, modèle) plutôt que les id, avec les valeurs qui ont servi à répondre.
- Pour « le plus » ou « le moins », garde les égalités : compare avec (SELECT MAX(...)) ou (SELECT MIN(...)) au lieu de LIMIT 1, avec les mêmes filtres dans la sous-requête.
- Entreprises : OpenAI, Anthropic, Google, DeepSeek, Mistral AI. Pays : 'États-Unis', 'Chine', 'France'.
- Pour un nom de modèle, utilise LIKE, par exemple nom LIKE '%Haiku%'.
- Date d'aujourd'hui : {today}.
- Si la base ne contient pas l'information demandée, réponds exactement : {impossible}"""

# Seules opérations autorisées par SQLite : lire des colonnes et appeler des fonctions (AVG, COUNT...)
ALLOWED_ACTIONS = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}


def generate_sql(question, failed_sql=None, error=None):
    """Demande au LLM d'écrire la requête SQL (ou de corriger celle qui a échoué)."""
    system = SQL_PROMPT.format(
        schema=Path(SCHEMA_FILE).read_text(encoding="utf-8"), today=date.today(), impossible=IMPOSSIBLE
    )
    user = f"Question : {question}"
    if error:
        user += f"\n\nCette requête a échoué :\n{failed_sql}\nErreur : {error}\nCorrige-la."
    sql = get_llm().invoke([("system", system), ("user", user)]).content
    return sql.replace("```sql", "").replace("```", "").strip().rstrip(";")


def run_select(sql):
    """Exécute la requête en lecture seule et renvoie (colonnes, lignes, tables lues, résultat tronqué ou non)."""
    tables = set()

    def authorize(action, arg1, *_):
        if action == sqlite3.SQLITE_READ:
            tables.add(arg1)
        return sqlite3.SQLITE_OK if action in ALLOWED_ACTIONS else sqlite3.SQLITE_DENY

    # Protection 1 : mode=ro ouvre le fichier en lecture seule
    with closing(sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)) as conn:
        conn.set_authorizer(authorize)  # Protection 2 : tout sauf SELECT est refusé
        deadline = time.monotonic() + MAX_SECONDS
        conn.set_progress_handler(lambda: time.monotonic() > deadline, 10_000)  # Protection 3 : durée limitée
        cursor = conn.execute(sql)
        if cursor.description is None:
            raise sqlite3.DatabaseError("seules les requêtes SELECT sont autorisées")
        columns = [d[0] for d in cursor.description]
        rows = cursor.fetchmany(MAX_ROWS + 1)
    return columns, rows[:MAX_ROWS], sorted(tables), len(rows) > MAX_ROWS


@tool(response_format="content_and_artifact")
def query_database(question: str):
    """Interroge la base SQL sur les entreprises d'IA, leurs modèles et leurs tarifs d'API.

    À utiliser pour les données chiffrées ou structurées : prix par million de tokens, dates de sortie,
    taille du contexte, poids ouverts, pays, PDG, ainsi que les comparaisons, classements, moyennes et comptages.
    Entreprises couvertes : OpenAI, Anthropic, Google, DeepSeek, Mistral AI.

    Args:
        question: la question complète en français (pas de SQL).
    """
    if not question.strip():
        return "Erreur : la question est vide.", {}

    sql, error = None, None
    for _ in range(MAX_ATTEMPTS):
        try:
            sql = generate_sql(question, sql, error)
        except Exception as e:
            return f"Erreur pendant la génération de la requête SQL : {e}", {"sql": sql}
        if sql.upper().startswith(IMPOSSIBLE):
            return "La base SQL ne contient pas cette information.", {}
        try:
            columns, rows, tables, truncated = run_select(sql)
            break
        except sqlite3.Error as e:
            error = str(e)
    else:
        return f"Erreur SQL : {error}\nRequête : {sql}", {"sql": sql}

    artifact = {"sql": sql, "tables": tables, "columns": columns, "rows": rows}
    if not rows:
        return f"Requête SQL : {sql}\nAucun résultat.", artifact

    table_text = "\n".join(" | ".join(str(v) for v in row) for row in [columns, *rows])
    note = f"\n(résultat limité aux {MAX_ROWS} premières lignes)" if truncated else ""
    content = f"Requête SQL : {sql}\nSource : base SQL, tables {', '.join(tables)}\nRésultat :\n{table_text}{note}"
    return content, artifact


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Quel est le prix moyen en sortie des modèles de chaque entreprise ?"
    print(f"Question : {question}\n")
    print(query_database.invoke({"question": question}))
