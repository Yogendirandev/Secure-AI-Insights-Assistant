from services.vector_service import search_pdf
from services.llm_service import ask_llm

def answer_pdf_query(query):

    docs = search_pdf(query)

    context = ""

    for doc in docs:
        context += doc.page_content

    prompt = f"""
    Answer using this context:

    {context}

    Question:
    {query}
    """

    return ask_llm(prompt)