"""Étapes 4 et 5 : Embeddings + Indexing & Storage."""
import chromadb
from sentence_transformers import SentenceTransformer

from src.chunker import chunk_documents
from src.loader import load_pdfs

EMBED_MODEL = "intfloat/multilingual-e5-small"
DB_DIR = "chroma_db"
COLLECTION = "llms_academy"

_model = None


def get_embedder():
    """Charge le modèle d'embedding une seule fois."""
    global _model
    if _model is None:
        _model = SentenceTransformer(EMBED_MODEL)
    return _model


def embed_texts(texts, prefix="passage: "):
    """Transforme des textes en vecteurs (E5 demande 'passage: ' ou 'query: ' devant le texte)."""
    vectors = get_embedder().encode([prefix + t for t in texts], normalize_embeddings=True)
    return vectors.tolist()


def build_index(chunks):
    """Calcule les embeddings des chunks et les stocke dans ChromaDB."""
    client = chromadb.PersistentClient(path=DB_DIR)
    try:
        client.delete_collection(COLLECTION)  # repartir d'un index propre
    except Exception:
        pass
    collection = client.create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})
    collection.add(
        ids=[c["id"] for c in chunks],
        documents=[c["text"] for c in chunks],
        embeddings=embed_texts([c["text"] for c in chunks]),
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks],
    )
    return collection


def get_collection():
    """Ouvre l'index déjà construit sur le disque."""
    return chromadb.PersistentClient(path=DB_DIR).get_collection(COLLECTION)


if __name__ == "__main__":
    chunks = chunk_documents(load_pdfs())
    collection = build_index(chunks)

    sample = collection.get(limit=1, include=["embeddings"])
    print(f"Modèle d'embedding : {EMBED_MODEL}")
    print(f"Vector store : ChromaDB ({DB_DIR}/), collection '{COLLECTION}', distance cosinus (index HNSW)")
    print(f"Nombre de vecteurs indexés : {collection.count()}")
    print(f"Dimension des vecteurs : {len(sample['embeddings'][0])}")
