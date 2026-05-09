import json
import pandas as pd
from services.llm_service import ask_llm
from config import DATA_PATH

# LOAD CSV FILES

regional = pd.read_csv(
    f"{DATA_PATH}/regional_performance.csv"
)

marketing = pd.read_csv(
    f"{DATA_PATH}/marketing_spend.csv"
)

# LOAD ONTOLOGY

with open("metadata/ontology.json", "r") as f:
    ontology = json.load(f)


def analyze_csv(query):

    query_lower = query.lower()

    datasets = {
        "regional_performance": regional,
        "marketing_spend": marketing
    }

    prompt = f"""
    You are a CSV analytics routing agent.

    Available CSV datasets:

    {json.dumps(ontology, indent=2)}

    User Query:
    {query}

    Decide:
    1. Which CSV dataset should be used
    2. Which column should be sorted
    3. Whether sorting should be ascending or descending

    Return ONLY valid JSON.

    Example:

    {{
      "dataset": "regional_performance",
      "sort_by": "monthly_active_users",
      "ascending": false
    }}
    """

    decision = ask_llm(prompt)

    # CLEAN RESPONSE

    decision = decision.replace("```json", "")
    decision = decision.replace("```", "")
    decision = decision.strip()

    try:

        parsed = json.loads(decision)

        dataset_name = parsed.get("dataset")
        sort_by = parsed.get("sort_by")
        ascending = parsed.get("ascending", False)

        if dataset_name not in datasets:
            return regional.head(5)

        df = datasets[dataset_name]

        if sort_by not in df.columns:
            return df.head(5)

        result = df.sort_values(
            by=sort_by,
            ascending=ascending
        ).head(5)

        return result

    except Exception:

        return regional.head(5)