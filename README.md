# Multi-Agent Research Assistant

A production-ready multi-agent AI research assistant built with **LangGraph**, **Gemini**, **Tavily**, **ChromaDB**, **FastAPI**, and **Streamlit**.

> Track B assignment prototype. The required-question runner saves two reports and per-run traces under `outputs/`.
> Provider billing is not exposed reliably by this prototype; use the Google AI and Tavily usage dashboards for actual spend.

## Architecture

```
User Input (topic)
       │
       ▼
┌─────────────────────────────────────────────┐
│              LangGraph Workflow              │
│                                             │
│  [1] Web Search Agent  ──── Tavily API      │
│         │                                   │
│  [2] PDF Agent  ────────── ChromaDB (RAG)   │
│         │                                   │
│  [3] Synthesis Agent  ───── Gemini LLM      │
│         │                                   │
│  [4] Fact-Check Agent  ──── Gemini LLM      │
└─────────────────────────────────────────────┘
       │
       ▼
  Structured Report
```

## Agents

| Agent | Role | Tool |
|-------|------|------|
| Web Search | Searches the internet for current information | Tavily API |
| PDF Agent | Retrieves relevant context from uploaded PDFs | ChromaDB |
| Synthesis | Combines all sources into a structured draft | Gemini |
| Fact-Checker | Verifies claims and produces the final report | Gemini |

## Setup

### 1. Clone and activate the virtual environment

```bash
cd multiagent-langgraph
python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
```

### 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` and fill in:

```
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your keys:
- Gemini: https://aistudio.google.com/app/apikey
- Tavily: https://app.tavily.com

### 3. Run the Streamlit app

```bash
venv\Scripts\streamlit run streamlit_app.py
```

### Run both Track B test questions

With `GOOGLE_API_KEY` and `TAVILY_API_KEY` set in the local `.env` file:

```bash
venv\Scripts\python run_required_questions.py
```

This writes `outputs/track_b_report_1.md`, `outputs/track_b_report_1_trace.json`,
and the corresponding `*_2` files. Do not commit `.env` or generated private data.

Research searches run in three parallel specialist lanes; Tavily page text is passed to the synthesis and verification stages.
The run trace records lane, tool, query, elapsed time, provider token/credit usage, estimated paid-equivalent cost,
and billed cost under the configured free-tier assumption. Generated report citations and claim-check results must
still be reviewed by a person before submission.

### 4. (Optional) Run the FastAPI backend

```bash
venv\Scripts\uvicorn app.api.main:app --reload
```

API docs available at: `http://localhost:8000/docs`

## Usage

1. Enter your API keys in the sidebar (or set them in `.env`)
2. Optionally upload PDFs to enrich the knowledge base
3. Type a research topic and click **Start Research**
4. View results across 5 tabs: Final Report, Fact-Check, Draft, Web Results, PDF Context

## Project Structure

```
multiagent-langgraph/
├── app/
│   ├── agents/
│   │   ├── web_search_agent.py   # Tavily web search
│   │   ├── pdf_agent.py          # ChromaDB RAG retrieval
│   │   ├── synthesis_agent.py    # Gemini synthesis
│   │   └── fact_check_agent.py   # Gemini fact-checking
│   ├── api/
│   │   └── main.py               # FastAPI endpoints
│   ├── graph/
│   │   └── research_graph.py     # LangGraph workflow
│   ├── models/
│   │   └── schemas.py            # Pydantic models
│   └── rag/
│       └── vector_store.py       # ChromaDB operations
├── data/                         # Place PDFs here
├── chroma_db/                    # Vector DB (auto-created)
├── streamlit_app.py              # Streamlit UI
├── requirements.txt
└── .env.example
```
