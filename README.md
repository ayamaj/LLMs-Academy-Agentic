# 🎓 LLMs Academy : assistant Agentic RAG multi-sources

Assistant qui répond aux questions sur les grands modèles de langage (ChatGPT, Claude, Gemini, DeepSeek, Mistral...).
Il choisit lui-même ses sources, les combine, vérifie sa réponse et cite d'où vient chaque information :

- 📄 **Documents** : cinq PDF, avec le retriever du mini-projet RAG précédent ;
- 🗄️ **Base SQL** : entreprises, modèles et tarifs, en lecture seule ;
- 🌐 **Web** : recherche Tavily, avec DuckDuckGo en secours.

Mini-projet du module *Prompt Engineering & Agentic IA*, 5ème année Génie Informatique DS, 2026/2027.

## Installation

Prérequis : Python 3 (projet testé avec la version 3.13) et une connexion Internet.

```bash
git clone https://github.com/ayamaj/LLMs-Academy-Agentic.git
cd LLMs-Academy-Agentic
python -m venv venv
venv\Scripts\activate          # Windows (Linux et Mac : source venv/bin/activate)
pip install -r requirements.txt
```

Copier `.env.example` en `.env`, puis y mettre les clés :

| Variable | Rôle | Où l'obtenir |
|---|---|---|
| `GROQ_API_KEY` | modèle de langage, obligatoire | https://console.groq.com/keys |
| `TAVILY_API_KEY` | recherche Web ; sans elle, DuckDuckGo est utilisé | https://app.tavily.com |

Le fichier `.env` ne doit jamais être publié.

## Lancement

```bash
streamlit run app.py
```

Au premier lancement, le modèle d'embedding est téléchargé et l'index des documents est construit. Cela peut prendre
quelques minutes. La base SQL est créée si elle n'existe pas.

Dans la barre latérale, on choisit l'architecture : agent unique ou multi-agent.

Avec le quota gratuit de Groq (100 appels par jour), on peut poser environ 20 questions par jour à l'agent unique.

## Architecture

**Architecture principale : agent unique** (`src/agent.py`, LangChain et LangGraph)

```
question -> garde-fous -> agent <-> outils (Documents, SQL, Web)
                            |  ^
                            v  | corriger ou rechercher encore
                         vérification -> réponse avec ses sources
```

**Architecture supplémentaire : multi-agent** (`src/multi_agent.py`). Un superviseur confie des tâches à trois agents
spécialisés (Documents, SQL, Web), puis rédige la réponse à partir de leurs rapports.

| Exigence | Fichier |
|---|---|
| Outil Documents | `src/tools/doc_tool.py`, `src/rag.py` |
| Outil SQL (langage naturel vers SQL, lecture seule) | `src/tools/sql_tool.py` |
| Outil Web | `src/tools/web_tool.py` |
| Choix des outils, reformulation, Reflection, mémoire, erreurs, limites | `src/agent.py` |
| Garde-fous | `src/guardrails.py` |
| Traçabilité (journal dans `logs/traces.jsonl`) | `src/tracing.py` |
| Interface | `app.py` |

## Base de données SQL

Trois tables liées par des clés étrangères : `entreprises` (5 lignes), `modeles` (18) et `tarifs` (23).

- `sql/schema.sql` : création des tables ;
- `sql/seed.sql` : données, avec l'URL de la source et la date de consultation ;
- `data/llms.db` : base SQLite déjà remplie.

Pour la recréer :

```bash
python -m src.database
```

## Tester chaque partie seule

```bash
python -m src.indexer                                     # reconstruit l'index des documents
python -m src.tools.doc_tool "Qui a fondé DeepSeek ?"     # outil Documents
python -m src.tools.sql_tool "Prix moyen par entreprise ?" # outil SQL
python -m src.tools.web_tool "actualités Mistral AI"      # outil Web
python -m src.agent "Qui a fondé DeepSeek ?"              # agent unique
python -m src.multi_agent "Qui a fondé DeepSeek ?"        # multi-agent
```

## Tests et comparaison

```bash
python -m tests.run_agent_tests     # 12 tests fonctionnels -> tests/agent_results.md
python -m tests.run_comparison      # RAG classique, agent unique et multi-agent, 15 questions
python -m tests.comparison_report   # tableaux et graphiques -> tests/comparison.md
```

Les deux premières commandes reprennent là où elles se sont arrêtées si le quota de Groq est épuisé.

| 15 questions communes | RAG classique | Agent unique | Multi-agent |
|---|---|---|---|
| Exactitude | 40 % | 90 % | 100 % |
| Temps moyen par question | 3,5 s | 21,8 s | 29,8 s |
| Appels au LLM par question | 1 | 4,8 | 7,3 |
| Tokens par question | 1 594 | 11 186 | 11 202 |

L'écart entre les deux architectures vient de deux questions seulement, avec une seule exécution par question.

Détails, limites et analyse : [comparison.md](tests/comparison.md) et
[comparison_analysis.md](tests/comparison_analysis.md).

## Corpus

Cinq articles Wikipédia en français (licence CC BY-SA 4.0) : ChatGPT, Claude, DeepSeek, Gemini et Grand modèle de
langage. Liens exacts : [data/SOURCES.md](data/SOURCES.md).
