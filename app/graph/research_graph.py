from langgraph.graph import StateGraph, END
from app.models.schemas import ResearchState
from app.agents.web_search_agent import web_search_agent
from app.agents.synthesis_agent import synthesis_agent
from app.agents.fact_check_agent import fact_check_agent


def should_continue_after_search(state: ResearchState) -> str:
    if state.get("error") and not state.get("web_results"):
        return "end"
    return "pdf_retrieval" if state.get("use_pdf_context", True) else "synthesis"


def pdf_retrieval_node(state: ResearchState) -> dict:
    # Import the optional PDF stack only when the user enables PDF retrieval.
    from app.agents.pdf_agent import pdf_agent
    return pdf_agent(state)


def should_continue_after_synthesis(state: ResearchState) -> str:
    if not state.get("synthesis"):
        return "end"
    return "fact_check"


def build_research_graph() -> StateGraph:
    graph = StateGraph(ResearchState)

    graph.add_node("web_search", web_search_agent)
    graph.add_node("pdf_retrieval", pdf_retrieval_node)
    graph.add_node("synthesis", synthesis_agent)
    graph.add_node("fact_check", fact_check_agent)

    graph.set_entry_point("web_search")

    graph.add_conditional_edges(
        "web_search",
        should_continue_after_search,
        {"pdf_retrieval": "pdf_retrieval", "synthesis": "synthesis", "end": END},
    )

    graph.add_edge("pdf_retrieval", "synthesis")

    graph.add_conditional_edges(
        "synthesis",
        should_continue_after_synthesis,
        {"fact_check": "fact_check", "end": END},
    )

    graph.add_edge("fact_check", END)

    return graph.compile()


research_graph = build_research_graph()


def run_research(topic: str, use_pdf_context: bool = True) -> ResearchState:
    initial_state: ResearchState = {
        "topic": topic,
        "web_results": [],
        "pdf_context": "" if not use_pdf_context else "",
        "synthesis": "",
        "fact_check_result": "",
        "final_report": "",
        "messages": [],
        "error": None,
        "trace": [],
        "use_pdf_context": use_pdf_context,
    }
    result = research_graph.invoke(initial_state)
    return result
