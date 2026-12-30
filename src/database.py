"""Base SQL : crée et remplit data/llms.db à partir des scripts du dossier sql/.
Lancer avec : python -m src.database
"""
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = "data/llms.db"
SCHEMA_FILE = "sql/schema.sql"
SEED_FILE = "sql/seed.sql"


def create_database(path=DB_PATH):
    """(Re)crée les tables puis insère les données."""
    with closing(sqlite3.connect(path)) as conn:
        conn.execute("PRAGMA foreign_keys = ON")  # SQLite ne vérifie pas les clés étrangères par défaut
        conn.executescript(Path(SCHEMA_FILE).read_text(encoding="utf-8"))
        conn.executescript(Path(SEED_FILE).read_text(encoding="utf-8"))
        conn.commit()


if __name__ == "__main__":
    create_database()
    print(f"Base créée : {DB_PATH}")
    with closing(sqlite3.connect(DB_PATH)) as conn:
        for table in ("entreprises", "modeles", "tarifs"):
            count = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"- {table} : {count} lignes")
