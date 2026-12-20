from app.models.schemas import ResearchState
from app.rag.vector_store import query_vector_store


def pdf_agent(state: ResearchState) -> dict:
    """Retrieves relevant context from ingested PDFs via ChromaDB."""
    topic = state["topic"]

    try:
        context = query_vector_store(topic, k=5)
        return {"pdf_context": context, "error": None}
    except Exception as e:
        return {
            "pdf_context": "No PDF context available.",
            "error": f"PDF retrieval failed: {str(e)}",
        }
