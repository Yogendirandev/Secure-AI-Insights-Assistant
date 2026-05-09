from services.llm_service import ask_llm

def synthesize_answer(query, data):

    prompt = f"""
    User Question:
    {query}

    Data:
    {data}

    Give concise business answer.
    """

    return ask_llm(prompt)