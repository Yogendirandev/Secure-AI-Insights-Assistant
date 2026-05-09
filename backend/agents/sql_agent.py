import re
import pandas as pd
from sqlalchemy import create_engine
from services.llm_service import ask_llm

engine = create_engine("sqlite:///movies.db")

def generate_sql(query):

    prompt = f"""
    Convert this business question into SQLite SQL.

    Database schema:

    Table: movies
    Columns:
    - movie_id
    - title
    - genre
    - release_year
    - budget_million_usd
    - box_office_million_usd

    Table: viewers
    Columns:
    - viewer_id
    - city
    - age
    - subscription_type
    - watch_hours_per_week

    Table: watch_activity
    Columns:
    - viewer_id
    - movie_id
    - watch_duration_minutes
    - completion_percentage
    - device_type

    Question:
    {query}

    STRICT RULES:
    - Return ONLY one SQLite SELECT query
    - Start directly with SELECT
    - Do NOT explain anything
    - Do NOT add markdown
    - Do NOT use ```sql
    - Do NOT add comments
    - Do NOT add source text
    - Do NOT wrap SQL in quotes
    - Do NOT say "Here is the SQL query"
    - Only SELECT queries allowed
    - Never use DELETE
    - Never use DROP
    - Never use UPDATE
    - Never generate multiple queries
    - Always use LIMIT 5, as data could be used for visuals
    """

    sql = ask_llm(prompt)

    sql = sql.replace("```sql", "")
    sql = sql.replace("```", "")

    match = re.search(
        r"(SELECT[\s\S]*?;)",
        sql,
        re.IGNORECASE
    )

    if match:
        sql = match.group(1)

    sql = sql.strip()

    sql = sql.strip('"')
    sql = sql.strip("'")

    sql = sql.strip()

    return sql


def run_sql(sql):

    blocked_words = [
        "drop",
        "delete",
        "update",
        "insert",
        "alter",
        "truncate"
    ]

    for word in blocked_words:
        if word in sql.lower():
            return "Blocked"

    df = pd.read_sql(sql, engine)

    return df