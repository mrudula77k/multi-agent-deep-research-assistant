import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from app.models.schemas import ResearchRequest, ResearchResponse, IngestRequest, IngestResponse
from app.graph.research_graph import run_research
from app.rag.vector_store import ingest_pdfs, ingest_data_dir

load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=True)

app = FastAPI(
    title="Multi-Agent Research Assistant",
    description="LangGraph-powered research assistant using Gemini + Tavily + ChromaDB",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Multi-Agent Research Assistant API is running."}


@app.get("/health")
def health():
    return {
        "status": "ok",
        "google_api_key": bool(os.getenv("GOOGLE_API_KEY")),
        "tavily_api_key": bool(os.getenv("TAVILY_API_KEY")),
    }


@app.post("/research", response_model=ResearchResponse)
def research(request: ResearchRequest):
    if not request.topic.strip():
        raise HTTPException(status_code=400, detail="Topic cannot be empty.")

    try:
        result = run_research(request.topic, use_pdf_context=request.use_pdf_context)
        return ResearchResponse(
            topic=result["topic"],
            web_results=result.get("web_results", []),
            pdf_context=result.get("pdf_context", ""),
            synthesis=result.get("synthesis", ""),
            fact_check_result=result.get("fact_check_result", ""),
            final_report=result.get("final_report", ""),
            error=result.get("error"),
            trace=result.get("trace", []),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ingest", response_model=IngestResponse)
def ingest(request: IngestRequest):
    try:
        count = ingest_pdfs(request.pdf_paths)
        return IngestResponse(ingested=count, message=f"Successfully ingested {count} document chunks.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ingest/data-dir", response_model=IngestResponse)
def ingest_from_data_dir():
    """Ingests all PDFs from the ./data directory."""
    try:
        count = ingest_data_dir()
        return IngestResponse(ingested=count, message=f"Ingested {count} chunks from ./data directory.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
