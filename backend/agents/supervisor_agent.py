import json
from services.llm_service import ask_llm

# LOAD ONTOLOGY FILE

with open("metadata/ontology.json", "r") as f:
    ontology = json.load(f)


def decide_source(query):

    prompt = f"""
    You are a data source routing agent.

    Decide the best source for the user query
    based ONLY on this ontology metadata.

    Ontology:
    {json.dumps(ontology, indent=2)}

    User Query:
    {query}

    RULES:
    - Return ONLY one word
    - Allowed outputs:
      sql
      csv
      pdf
    - No explanation
    - No extra text
    """

    decision = ask_llm(prompt).strip().lower()

    if "sql" in decision:
        return "sql"

    elif "csv" in decision:
        return "csv"

    else:
        return "pdf"