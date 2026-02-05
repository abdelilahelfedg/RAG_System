from rank_bm25 import BM25Okapi
from nltk.corpus import stopwords

def build_bm25(documents):
    tokenized = [doc.lower().split() for doc in documents]
    return BM25Okapi(tokenized)

def bm25_search(bm25, query, documents, k=5):
    stop_words = set(stopwords.words("english"))
    tokens = [w for w in query.lower().split() if w not in stop_words]
    return bm25.get_top_n(tokens, documents, n=k)