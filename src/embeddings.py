import ollama
from src.config import OLLAMA_EMBED_MODEL

def embed_documents(documents):
    embedded = []

    for doc in documents:
        response = ollama.embeddings(
            model=OLLAMA_EMBED_MODEL,
            prompt=doc["text"]
        )

        embedded.append({
            "id": doc["id"],
            "embedding": response["embedding"],
            "metadata": doc["metadata"],
            "text": doc["text"]
        })

    return embedded
