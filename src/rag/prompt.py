
def build_prompt(context, question):
    return f"""
        You are an assistant that answers based on the provided context.
        Answer with the exact information only.

        CONTEXT:
        {context}

        QUESTION:
        {question}

        If the answer is not present, say: Information not available.
    """
