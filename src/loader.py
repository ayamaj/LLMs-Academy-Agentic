"""Étapes 1 et 2 : Loading + Parsing & Preprocessing."""
import re
from pathlib import Path

import pymupdf

DATA_DIR = "data/documents"
# Titres de sections à partir desquels on arrête la lecture (listes de liens, sans contenu utile)
STOP_TITLES = {"Notes et références", "Références", "Bibliographie", "Voir aussi"}
# Début de la liste des références (souvent extraite AVANT le titre sur la même page)
REF_START = r"^(1|a)\. |Cet article est partiellement"


def clean_text(text):
    """Nettoie le texte brut extrait d'une page PDF."""
    text = text.replace("\xa0", " ")              # espaces insécables -> espaces normaux
    text = re.sub(r"https?://\S+", "", text)      # supprimer les URLs
    text = re.sub(r"-\n", "-", text)              # mots coupés en fin de ligne
    text = text.replace("\n", " ")                # retours à la ligne -> espaces
    text = re.sub(r"\s+([.,)])", r"\1", text)     # pas d'espace avant . , )
    text = re.sub(r"\s{2,}", " ", text)           # espaces multiples -> un seul
    return text.strip()


def load_pdfs(folder=DATA_DIR):
    """Charge chaque PDF page par page et renvoie une liste de {source, page, text}."""
    pages = []
    for path in sorted(Path(folder).glob("*.pdf")):
        doc = pymupdf.open(path)
        for num, page in enumerate(doc, start=1):
            lines = page.get_text().split("\n")
            # Chercher un titre de fin (ex. "Notes et références") sur cette page
            stop = next((i for i, line in enumerate(lines) if line.strip() in STOP_TITLES), None)
            if stop is not None:
                ref = next((i for i, line in enumerate(lines) if re.search(REF_START, line.strip())), stop)
                lines = lines[:min(stop, ref)]
            text = clean_text("\n".join(lines))
            if text:
                pages.append({"source": path.name, "page": num, "text": text})
            if stop is not None:
                break  # on ignore la suite du document (références)
    return pages


if __name__ == "__main__":
    pages = load_pdfs()

    print("=== Documents chargés ===")
    for name in sorted({p["source"] for p in pages}):
        doc_pages = [p for p in pages if p["source"] == name]
        nb_chars = sum(len(p["text"]) for p in doc_pages)
        print(f"- {name} : {len(doc_pages)} pages gardées, {nb_chars} caractères")
    print(f"Total : {len(pages)} pages\n")

    print("=== Extrait après extraction / prétraitement ===")
    first = pages[0]
    print(f"[{first['source']} - page {first['page']}]")
    print(first["text"][:800])
