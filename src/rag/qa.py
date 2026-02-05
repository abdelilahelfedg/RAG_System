import ollama
from src.config import OLLAMA_LLM_MODEL

def generate_answer(prompt):
    response = ollama.chat(
        model=OLLAMA_LLM_MODEL,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]
