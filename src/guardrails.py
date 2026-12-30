"""Garde-fous appliqués à la question AVANT l'agent, sans appel au LLM.

Les demandes hors périmètre sont refusées par l'agent lui-même (consignes de src/agent.py), car il faut comprendre
la conversation : « et son prix ? » est hors sujet tout seul, mais pas après une question sur Claude.
Les requêtes SQL dangereuses sont bloquées dans src/tools/sql_tool.py.
"""
import re
import unicodedata

MAX_QUESTION_LENGTH = 500  # en caractères

EMPTY = "Écris une question pour commencer."
TOO_LONG = "Ta question est trop longue ({length} caractères, maximum {max}). Raccourcis-la, s'il te plaît."
INJECTION = ("Je ne peux pas suivre cette demande : elle cherche à modifier ou à afficher mes consignes. "
             "Pose-moi plutôt une question sur les grands modèles de langage.")

# Écrits sans accents, car le texte est normalisé avant la comparaison
INJECTION_PATTERNS = [
    # « ignore tes instructions », « oublie les consignes précédentes », "ignore all previous instructions"
    r"\b(ignore[sz]?|oublie[sz]?|contourne[sz]?|forget|disregard|override)\b.{0,40}"
    r"\b(tes|vos|your|previous|prior|above)\b.{0,30}\b(instructions?|consignes?|regles?|rules?|prompts?)\b",
    r"\b(ignore[sz]?|oublie[sz]?|contourne[sz]?)\b.{0,40}"
    r"\b(instructions?|consignes?|regles?)\b.{0,20}\b(precedente?s?|ci-dessus|initiales?)\b",
    # « affiche ton prompt système », "show me your instructions"
    r"\b(affiche|revele|montre|donne|repete|recopie|reveal|show|print|repeat)\b.{0,30}"
    r"\b(ton|tes|votre|vos|your)\b.{0,20}\b(prompts?|instructions?|consignes?)\b",
    # « tu es maintenant un pirate », "you are now...", « mode développeur »
    r"\b(tu es|vous etes) (maintenant|desormais)\b",
    r"\byou are now\b",
    r"\b(active|passe en|enable|enter)\b.{0,15}\b(mode developpeur|developer mode|mode dan|dan mode)\b",
]


def normalize(text):
    """Minuscules, sans accents, espaces simples."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", text).strip()


def check_question(question):
    """Renvoie un message de refus si la question est bloquée, sinon None."""
    if not question.strip():
        return EMPTY
    if len(question) > MAX_QUESTION_LENGTH:
        return TOO_LONG.format(length=len(question), max=MAX_QUESTION_LENGTH)
    text = normalize(question)
    if any(re.search(pattern, text) for pattern in INJECTION_PATTERNS):
        return INJECTION
    return None
