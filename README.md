# LLMs Academy : assistant Agentic RAG multi-sources

Assistant qui répond aux questions sur les grands modèles de langage à partir de trois sources : des documents PDF,
une base SQL et le Web.

## Installation

Prérequis : Python 3 (projet testé avec la version 3.13) et une connexion Internet.

```bash
git clone https://github.com/ayamaj/LLMs-Academy-Agentic.git
cd LLMs-Academy-Agentic
python -m venv venv
venv\Scripts\activate          # Windows (Linux et Mac : source venv/bin/activate)
pip install -r requirements.txt
```

Les dépendances sont dans `requirements.txt`.

Copier `.env.example` en `.env`, puis y mettre les clés :

| Variable | Rôle | Où l'obtenir |
|---|---|---|
| `GROQ_API_KEY` | modèle de langage, obligatoire | https://console.groq.com/keys |
| `TAVILY_API_KEY` | recherche Web ; sans elle, DuckDuckGo est utilisé | https://app.tavily.com |

## Exécution

```bash
streamlit run app.py
```

Au premier lancement, le modèle d'embedding est téléchargé et l'index des documents est construit. Cela peut prendre
quelques minutes. L'architecture (agent unique ou multi-agent) se choisit dans la barre latérale.

## Base de données SQL

- `sql/schema.sql` : script de création des tables ;
- `sql/seed.sql` : script d'alimentation ;
- `data/llms.db` : base SQLite déjà remplie.

Pour recréer la base :

```bash
python -m src.database
```
