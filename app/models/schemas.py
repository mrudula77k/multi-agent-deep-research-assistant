from typing import Annotated, Any
from typing_extensions import TypedDict
from pydantic import BaseModel
from langgraph.graph.message import add_messages


class ResearchState(TypedDict):
    topic: str
    web_results: list[str]
    pdf_context: str
    synthesis: str
    fact_check_result: str
    final_report: str
    messages: Annotated[list, add_messages]
    error: str | None
    trace: list[dict[str, Any]]
    use_pdf_context: bool


class ResearchRequest(BaseModel):
    topic: str
    use_pdf_context: bool = True


class ResearchResponse(BaseModel):
    topic: str
    web_results: list[str]
    pdf_context: str
    synthesis: str
    fact_check_result: str
    final_report: str
    error: str | None = None
    trace: list[dict[str, Any]] = []


class IngestRequest(BaseModel):
    pdf_paths: list[str]


class IngestResponse(BaseModel):
    ingested: int
    message: str
