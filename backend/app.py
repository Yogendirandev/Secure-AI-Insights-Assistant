from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from graph.workflow import graph

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/chat")
def chat(data: dict):

    result = graph.invoke({
        "query": data["query"]
    })

    print("\n===== FINAL RESPONSE =====")
    print(result)
    print("==========================\n")

    return {
        "answer": result.get("answer"),
        "source": result.get("source"),
        "chart": result.get("chart")
    }