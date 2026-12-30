"""Étape 3 : Chunking & Metadata."""
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.loader import load_pdfs

CHUNK_SIZE = 1000     # en caractères
CHUNK_OVERLAP = 200   # en caractères


def chunk_documents(pages):
    """Découpe chaque page en chunks et garde source, page et identifiant."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[". ", " ", ""],   # couper d'abord entre les phrases, puis entre les mots
        keep_separator="end",         # le point reste à la fin de la phrase
    )
    chunks = []
    for p in pages:
        for i, piece in enumerate(splitter.split_text(p["text"])):
            chunks.append({
                "id": f"{p['source']}_p{p['page']}_c{i}",
                "text": piece,
                "source": p["source"],
                "page": p["page"],
            })
    return chunks


if __name__ == "__main__":
    chunks = chunk_documents(load_pdfs())
    print(f"chunk_size={CHUNK_SIZE}, chunk_overlap={CHUNK_OVERLAP} (caractères)")
    print(f"Nombre total de chunks : {len(chunks)}\n")

    for c in chunks[10:12]:
        print(f"--- id={c['id']} | source={c['source']} | page={c['page']} | {len(c['text'])} car.")
        print(c["text"], "\n")
