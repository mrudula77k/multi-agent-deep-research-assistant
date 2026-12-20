"""Run both assignment Track B questions and save each report with its run trace."""
import json
import argparse
import time
from datetime import datetime, timezone
from pathlib import Path

from app.graph.research_graph import run_research

QUESTIONS = [
    "Compare the leading real-time conversational video / AI avatar platforms: pricing, latency, API features, funding and main customers.",
    "What does current peer-reviewed research say about how well nervous-system regulation techniques reduce workplace stress?",
]
OUT = Path(__file__).resolve().parent / "outputs"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", type=int, choices=(1, 2), help="run only one of the two required questions")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    selected = [(args.only, QUESTIONS[args.only - 1])] if args.only else list(enumerate(QUESTIONS, 1))
    for index, question in selected:
        started_at = datetime.now(timezone.utc).isoformat()
        started = time.perf_counter()
        result = run_research(question, use_pdf_context=False)
        elapsed_ms = round((time.perf_counter() - started) * 1000)
        slug = f"track_b_report_{index}"
        report = result.get("final_report") or result.get("synthesis") or "No report generated."
        (OUT / f"{slug}.md").write_text(
            f"# Track B report {index}\n\nQuestion: {question}\n\n"
            f"Run time: {elapsed_ms} ms\n\n{report}\n",
            encoding="utf-8",
        )
        steps = result.get("trace", [])
        trace = {
            "question": question,
            "started_at_utc": started_at,
            "elapsed_ms": elapsed_ms,
            "steps": steps,
            "totals": {
                "tavily_api_credits": sum(step.get("usage", {}).get("api_credits", 0) for step in steps),
                "billed_cost_usd": round(sum(step.get("billed_cost_usd", 0) for step in steps), 8),
                "paid_equivalent_usd": round(sum(step.get("paid_equivalent_usd", 0) for step in steps), 8),
            },
            "cost_note": "Free-tier billed cost is shown as $0. Paid-equivalent estimates use the published per-credit/token rates and can change; check provider dashboards for account totals.",
            "error": result.get("error"),
        }
        (OUT / f"{slug}_trace.json").write_text(json.dumps(trace, indent=2), encoding="utf-8")
        print(f"Saved {slug}.md and {slug}_trace.json ({elapsed_ms} ms)")


if __name__ == "__main__":
    main()
