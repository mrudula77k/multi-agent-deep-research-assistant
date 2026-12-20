import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from dotenv import load_dotenv
from tavily import TavilyClient
from app.models.schemas import ResearchState

load_dotenv(Path(__file__).resolve().parents[2] / ".env", override=True)


def _lanes(topic: str) -> dict[str, str]:
    low = topic.lower()
    if "avatar" in low or "video" in low:
        return {
            "Pricing and API features": f"{topic} pricing API features developer documentation",
            "Latency and capabilities": f"{topic} real-time latency product capabilities",
            "Funding and customers": f"{topic} company funding customers deployments",
        }
    if "stress" in low or "nervous-system" in low:
        return {
            "Peer-reviewed evidence": f"{topic} peer reviewed systematic review meta analysis",
            "Workplace outcomes": f"{topic} workplace employees randomized controlled trial",
            "Methods and limitations": f"{topic} intervention study design limitations",
        }
    return {"Background": f"{topic} background overview", "Evidence": f"{topic} evidence research findings",
            "Counterpoints": f"{topic} limitations disagreements counter evidence"}


def web_search_agent(state: ResearchState) -> dict:
    """Run three independent specialist searches concurrently and retain page text."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return {"web_results": [], "trace": [], "error": "TAVILY_API_KEY not set."}

    def search_lane(role_query):
        role, query = role_query
        start = time.perf_counter()
        response = TavilyClient(api_key=api_key).search(
            query=query, max_results=2, search_depth="advanced",
            include_answer=False, include_raw_content=True,
        )
        return role, query, response, round((time.perf_counter() - start) * 1000)

    try:
        results, trace = [], []
        with ThreadPoolExecutor(max_workers=3) as pool:
            futures = [pool.submit(search_lane, item) for item in _lanes(state["topic"]).items()]
            for future in as_completed(futures):
                role, query, response, elapsed = future.result()
                usage = response.get("usage") or {}
                credits = usage.get("credits") if isinstance(usage, dict) else None
                credits = credits if credits is not None else 2  # Tavily advanced search: 2 credits/request.
                trace.append({"agent": role, "tool": "Tavily search/page extraction", "latency_ms": elapsed,
                              "usage": {"api_credits": credits, "usage_reported_by_provider": bool(usage)},
                              "billing_tier": "free", "billed_cost_usd": 0.0,
                              "paid_equivalent_usd": round(credits * 0.008, 6), "query": query})
                for item in response.get("results", []):
                    source_id = f"S{len(results) + 1}"
                    text = (item.get("raw_content") or item.get("content", ""))[:1400]
                    results.append(f"[{source_id}] [{role}] {item.get('title', 'Untitled')}\nURL: {item.get('url', '')}\n{text}")
        return {"web_results": results, "trace": trace, "error": None}
    except Exception as exc:
        return {"web_results": [], "trace": [{"agent": "parallel_research", "error": str(exc)}],
                "error": f"Web search failed: {exc}"}
