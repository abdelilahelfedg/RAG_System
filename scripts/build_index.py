import nltk
nltk.download("stopwords")

from src.config import (
    BASE_URL,
    NEWS_API_KEY
)
from src.data_loader import load_data
from src.embeddings import embed_documents
from src.vectorstore import get_collection


def build_index():
    params = {
        "q": "(soccer OR \"association football\" OR \"world football\") AND (player OR match OR transfer OR cup OR tournament) NOT (NFL OR \"American football\" OR NCAA OR quarterback OR touchdown)",
        "language": "en",
        "sources": "bbc-sport, sky-sports, the-guardian-uk, goal, fourfourtwo, marca, lequipe, rmc-sport",
        "sortBy": "relevancy",
        "apiKey": NEWS_API_KEY
    }

    print("📡 Fetching sports news...")
    documents = load_data(BASE_URL, params)
    print(f"✅ {len(documents)} articles loaded")

    print("🧠 Generating embeddings...")
    embedded_docs = embed_documents(documents)

    print("💾 Storing embeddings in ChromaDB...")
    collection = get_collection()

    collection.add(
        ids=[doc["id"] for doc in embedded_docs],
        embeddings=[doc["embedding"] for doc in embedded_docs],
        metadatas=[doc["metadata"] for doc in embedded_docs],
        documents=[doc["text"] for doc in embedded_docs]
    )

    print(f"🎉 Index built successfully ({collection.count()} documents)")


if __name__ == "__main__":
    build_index()
