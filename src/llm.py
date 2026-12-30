"""LLM partagé par les outils et l'agent (le même modèle que RAG_1, pour une comparaison équitable)."""
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # lit GROQ_API_KEY depuis le fichier .env

LLM_MODEL = "openai/gpt-oss-120b"


def get_llm():
    return ChatGroq(model=LLM_MODEL, temperature=0)
