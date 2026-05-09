from typing import TypedDict

from langgraph.graph import StateGraph

from agents.security_agent import check_security
from agents.supervisor_agent import decide_source
from agents.sql_agent import generate_sql, run_sql
from agents.csv_agent import analyze_csv
from agents.pdf_agent import answer_pdf_query
from agents.visualization_agent import create_chart_payload
from agents.synthesis_agent import synthesize_answer

class GraphState(TypedDict):

    query: str
    source: str
    data: str
    answer: str
    chart: dict

def security_node(state):

    allowed = check_security(state["query"])

    if not allowed:

        return {
            "answer": "Access denied due to sensitive data request."
        }

    return state

def supervisor_node(state):

    source = decide_source(state["query"])

    return {
        "source": source
    }

def sql_node(state):

    sql = generate_sql(state["query"])

    df = run_sql(sql)

    return {
        "data": df.to_string(),
        "chart": create_chart_payload(df)
    }

def csv_node(state):

    df = analyze_csv(state["query"])

    return {
        "data": df.to_string(),
        "chart": create_chart_payload(df)
    }

def pdf_node(state):

    answer = answer_pdf_query(state["query"])

    return {
        "answer": answer,
        "source": "pdf",
        "chart": None
    }

def synthesis_node(state):

    answer = synthesize_answer(
        state["query"],
        state["data"]
    )

    return {
        "answer": answer,
        "chart": state.get("chart"),
        "source": state.get("source")
    }

builder = StateGraph(GraphState)

builder.add_node("security", security_node)
builder.add_node("supervisor", supervisor_node)
builder.add_node("sql", sql_node)
builder.add_node("csv", csv_node)
builder.add_node("pdf", pdf_node)
builder.add_node("synthesis", synthesis_node)

builder.set_entry_point("security")

builder.add_edge("security", "supervisor")

builder.add_conditional_edges(
    "supervisor",
    lambda state: state["source"],
    {
        "sql": "sql",
        "csv": "csv",
        "pdf": "pdf"
    }
)

builder.add_edge("sql", "synthesis")
builder.add_edge("csv", "synthesis")

graph = builder.compile()