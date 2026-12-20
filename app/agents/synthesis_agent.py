import os
import time
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from app.models.schemas import ResearchState

load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=True)


def synthesis_agent(state: ResearchState) -> dict:
    """Synthesizes web results and PDF context into a coherent draft."""
    topic = state["topic"]
    web_results = state.get("web_results", [])
    pdf_context = state.get("pdf_context", "")

    web_text = "\n\n".join(web_results) if web_results else "No web results available."

    llm = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.3,
    )

    system = SystemMessage(content=(
        "You are a careful deep-research writer. Use only supplied source material. "
        "Cite every factual sentence with one or more source IDs exactly as [S1]. Never invent a citation. "
        "If evidence is missing, say so. Return these sections: Executive summary; Findings by sub-question; "
        "Confidence for each key finding (High/Medium/Low with reason); Conflicting sources; Open questions; "
        "Full source list (source ID, title, URL). Preserve distinctions between measured values, company claims, "
        "and estimates."
    ))

    human = HumanMessage(content=(
        f"Research Topic: {topic}\n\n"
        f"=== Web Search Results ===\n{web_text}\n\n"
        f"=== Document Context (PDFs) ===\n{pdf_context}\n\n"
        "Write a concise report that answers the question and follows the required sections. "
        "Every factual claim must have an inline citation to a supplied source ID."
    ))

    try:
        started = time.perf_counter()
        response = llm.invoke([system, human])
        usage = getattr(response, "usage_metadata", None) or {}
        input_tokens = usage.get("input_tokens") if isinstance(usage, dict) else None
        output_tokens = usage.get("output_tokens") if isinstance(usage, dict) else None
        paid_equiv = ((input_tokens or 0) * 0.75 + (output_tokens or 0) * 3.75) / 1_000_000
        trace = list(state.get("trace", [])) + [{"agent": "synthesis", "tool": os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
                 "latency_ms": round((time.perf_counter() - started) * 1000),
                 "usage": {"input_tokens": input_tokens, "output_tokens": output_tokens,
                           "total_tokens": usage.get("total_tokens") if isinstance(usage, dict) else None},
                 "billing_tier": "free", "billed_cost_usd": 0.0,
                 "paid_equivalent_usd": round(paid_equiv, 8)}]
        content = response.content
        if isinstance(content, list):
            content = "\n".join(str(part.get("text", "")) if isinstance(part, dict) else str(part) for part in content)
        return {"synthesis": content, "trace": trace, "error": None}
    except Exception as e:
        return {"synthesis": "", "error": f"Synthesis failed: {str(e)}"}
