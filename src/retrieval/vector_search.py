import ollama
from src.config import OLLAMA_EMBED_MODEL

def vector_search(collection, query, k=5):
    query_vector = ollama.embeddings(
        model=OLLAMA_EMBED_MODEL,
        prompt=query
    )["embedding"]

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=k
    )

    return results["documents"][0]