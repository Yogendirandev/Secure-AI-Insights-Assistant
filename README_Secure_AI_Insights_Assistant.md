# Secure AI Insights Assistant

AI-powered enterprise analytics assistant using:

- React Frontend
- FastAPI Backend
- LangGraph Multi-Agent Workflow
- Ollama LLM
- SQLite + CSV + PDF Data Sources
- ChromaDB Vector Search
- Chart Visualization

---

# Project Overview

Secure AI Insights Assistant is a multi-agent enterprise analytics platform capable of analyzing structured and unstructured business data using local LLMs.

The system intelligently routes user queries to the most suitable data source using ontology-based reasoning and generates:

- business insights
- visual analytics
- semantic document answers
- secure AI-generated summaries

The application supports:

- SQL analytics
- CSV analytics
- PDF semantic retrieval
- AI synthesis
- chart generation
- source tracing

while running completely on local infrastructure using Ollama.

---

# Why This Architecture Was Chosen

This architecture was designed to simulate a real-world enterprise AI analytics system where organizations store data across multiple formats such as:

- databases
- CSV reports
- executive PDF documents

A multi-agent architecture was chosen because:

- different data sources require different processing strategies
- structured and unstructured data need separate pipelines
- routing logic improves scalability and modularity
- individual agents can be upgraded independently
- security filtering can be enforced centrally

LangGraph was selected because it enables:

- stateful AI workflows
- dynamic routing
- agent orchestration
- graph-based execution pipelines

Ollama was used to enable:

- local LLM execution
- privacy-preserving inference
- offline capability
- reduced cloud dependency

---

# Data Sources

The project uses multiple data formats:

## SQLite Database

Used for:

- movie analytics
- viewer analytics
- watch activity analytics

Some CSV datasets were converted into SQL tables to support:

- relational querying
- aggregation
- ranking analytics
- chart generation

---

## CSV Files

Used directly for:

- regional performance analytics
- marketing campaign analytics

CSV files support:

- quick tabular analysis
- lightweight analytics
- business metric comparisons

---

## PDF Knowledge Base

Used for:

- executive reports
- policy documents
- internal business insights

A Retrieval-Augmented Generation (RAG) pipeline was implemented using:

- PyPDFLoader
- LangChain chunking
- HuggingFace embeddings
- ChromaDB vector search

This enables semantic search and contextual question answering over enterprise documents.

# Features

- Multi-agent AI workflow
- SQL analytics agent
- CSV analytics agent
- PDF semantic search agent
- Ontology-based intelligent routing
- Security filtering
- Chart generation
- Source tracing
- Markdown responses
- Local LLM support using Ollama

---

# Backend Setup

## Create Virtual Environment

python -m venv venv

## Activate Environment

venv\Scripts\activate

## Install Dependencies

pip install -r requirements.txt

# Ollama Setup

## Pull Mistral Model

ollama pull mistral

## Start Ollama

set OLLAMA_LLM_LIBRARY=cpu
ollama serve

# Frontend Setup

## Install Packages

npm install
npm install axios react-markdown react-chartjs-2 chart.js

## Run Frontend

npm run dev

# Backend Run

uvicorn app:app

# Multi-Agent Workflow

User Query
↓
Security Agent
↓
Supervisor Agent
↓
(SQL / CSV / PDF Agent)
↓
Visualization Agent
↓
Synthesis Agent
↓
Frontend Response

---

# Ontology Routing

Ontology file:
backend/metadata/ontology.json

Used for:

- intelligent routing
- schema awareness
- source selection

---

# Response Format

```json
{
  "answer": "AI response",
  "source": "sql",
  "chart": {
    "labels": [],
    "values": []
  }
}

---

# Author

Yogendiran
Integrated M.Tech Software Engineering
VIT University
```
