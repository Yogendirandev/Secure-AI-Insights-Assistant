import ollama
from config import MODEL_NAME

SYSTEM_PROMPT = """
You are a secure AI analytics assistant.

Rules:
- Keep answers concise
- Maximum 120 words
- Direct answers only
- Mention source used
- Never expose sensitive data
"""

def ask_llm(prompt):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]