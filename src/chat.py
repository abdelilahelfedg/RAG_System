import nltk
nltk.download("stopwords")

from src.vectorstore import get_collection
from src.retrieval.bm25 import build_bm25, bm25_search
from src.retrieval.vector_search import vector_search
from src.retrieval.hybrid import hybrid_search
from src.rag.prompt import build_prompt
from src.rag.qa import generate_answer

def run_chat():
    collection = get_collection()
    all_docs = collection.get()["documents"]

    bm25 = build_bm25(all_docs)

    print("🔵 RAG Hybrid Sports QA Chat (type 'exit' to quit)\n")

    while True:
        query = input("🧑 Question: ")
        if query.lower() == "exit":
            break

        vector_docs = vector_search(collection, query)
        keyword_docs = bm25_search(bm25, query, all_docs)

        combined_docs = hybrid_search(vector_docs, keyword_docs)

        context = "\n\n".join(combined_docs)

        prompt = build_prompt(context, query)
        answer = generate_answer(prompt)

        print(f"\n🤖 Answer: {answer}\n")

if __name__ == "__main__":
    run_chat()
