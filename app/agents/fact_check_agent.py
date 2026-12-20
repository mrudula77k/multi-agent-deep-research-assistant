import os
import time
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from app.models.schemas import ResearchState

load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=True)


def fact_check_agent(state: ResearchState) -> dict:
    """Fact-checks the synthesis against the raw web and PDF sources."""
    synthesis = state.get("synthesis", "")
    web_results = state.get("web_results", [])
    pdf_context = state.get("pdf_context", "")

    if not synthesis:
        return {"fact_check_result": "Nothing to fact-check.", "final_report": "", "error": None}

    web_text = "\n\n".join(web_results) if web_results else "No web sources."

    llm = ChatGoogleGenerativeAI(
        model=os.getenv("GEMINI_MODEL", "gemini-2.0-flash"),
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.1,
    )

    system = SystemMessage(content=(
        "You are an independent claim verifier. Check every factual sentence against the supplied source text.\n"
        "Reject unsupported claims: remove them or mark them 'Not verified' and list them for revision. "
        "Check that each [S#] citation exists and directly supports its claim. Flag conflicting sources. "
        "Do not treat a search snippet or model-generated summary as primary evidence. Provide a confidence "
        "level and reason for each key finding. Correct the draft using only verified claims.\n"
        "Format your response as:\n"
        "## Claim verification\n| Claim | Citation | Status | Reason |\n"
        "## Rejected or revised claims\n<list>\n\n## Final Report\n<verified report with required sections and citations>"
    ))

    human = HumanMessage(content=(
        f"=== Draft to Fact-Check ===\n{synthesis}\n\n"
        f"=== Source: Web Results ===\n{web_text}\n\n"
        f"=== Source: PDF Context ===\n{pdf_context}"
    ))

    try:
        started = time.perf_counter()
        response = llm.invoke([system, human])
        usage = getattr(response, "usage_metadata", None) or {}
        input_tokens = usage.get("input_tokens") if isinstance(usage, dict) else None
        output_tokens = usage.get("output_tokens") if isinstance(usage, dict) else None
        paid_equiv = ((input_tokens or 0) * 0.75 + (output_tokens or 0) * 3.75) / 1_000_000
        content = response.content
        if isinstance(content, list):
            content = "\n".join(str(part.get("text", "")) if isinstance(part, dict) else str(part) for part in content)

        fact_notes = content
        final_report = content

        if "## Final Report" in content:
            parts = content.split("## Final Report", 1)
            fact_notes = parts[0].strip()
            final_report = parts[1].strip()

        return {
            "fact_check_result": fact_notes,
            "final_report": final_report,
            "trace": list(state.get("trace", [])) + [{"agent": "claim_verification", "tool": os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
                      "latency_ms": round((time.perf_counter() - started) * 1000),
                      "usage": {"input_tokens": input_tokens, "output_tokens": output_tokens,
                                "total_tokens": usage.get("total_tokens") if isinstance(usage, dict) else None},
                      "billing_tier": "free", "billed_cost_usd": 0.0,
                      "paid_equivalent_usd": round(paid_equiv, 8)}],
            "error": None,
        }
    except Exception as e:
        return {
            "fact_check_result": "",
            "final_report": synthesis,
            "error": f"Fact-check failed: {str(e)}",
        }
