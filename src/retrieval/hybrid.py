
def hybrid_search(vector_docs, keyword_docs):
    return list(set(vector_docs + keyword_docs))
