import sys
import os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔬",
    layout="wide",
)

st.title("🔬 Multi-Agent Research Assistant")
st.caption("Powered by LangGraph · Gemini · Tavily · ChromaDB")

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")

    google_api_key = st.text_input(
        "Google (Gemini) API Key",
        value=os.getenv("GOOGLE_API_KEY", ""),
        type="password",
    )
    tavily_api_key = st.text_input(
        "Tavily API Key",
        value=os.getenv("TAVILY_API_KEY", ""),
        type="password",
    )

    if google_api_key:
        os.environ["GOOGLE_API_KEY"] = google_api_key
    if tavily_api_key:
        os.environ["TAVILY_API_KEY"] = tavily_api_key

    st.divider()
    st.header("📄 PDF Ingestion")
    uploaded_files = st.file_uploader(
        "Upload PDFs to knowledge base",
        type=["pdf"],
        accept_multiple_files=True,
    )

    if uploaded_files and st.button("Ingest PDFs", use_container_width=True):
        data_dir = Path("./data")
        data_dir.mkdir(exist_ok=True)
        saved_paths = []
        for f in uploaded_files:
            dest = data_dir / f.name
            dest.write_bytes(f.read())
            saved_paths.append(str(dest))

        with st.spinner("Ingesting PDFs into ChromaDB..."):
            from app.rag.vector_store import ingest_pdfs
            count = ingest_pdfs(saved_paths)
        st.success(f"Ingested {count} chunks from {len(saved_paths)} PDF(s).")

    st.divider()
    use_pdf = st.toggle("Use PDF knowledge base", value=True)
    st.caption("Toggle off to use web search only.")

# ── Main area ────────────────────────────────────────────────────────────────
topic = st.text_input(
    "Research Topic",
    placeholder="e.g. Impact of quantum computing on modern cryptography",
)

run_btn = st.button("🚀 Start Research", type="primary", use_container_width=True)

if run_btn:
    if not topic.strip():
        st.error("Please enter a research topic.")
    elif not google_api_key:
        st.error("Please enter your Google API key in the sidebar.")
    elif not tavily_api_key:
        st.error("Please enter your Tavily API key in the sidebar.")
    else:
        from app.graph.research_graph import run_research

        progress = st.progress(0, text="Starting research pipeline...")

        progress.progress(10, text="🌐 Agent 1: Searching the web (Tavily)...")
        with st.spinner("Running multi-agent pipeline…"):
            progress.progress(10, text="🌐 Agent 1: Searching the web (Tavily)...")
            result = None

            import threading

            def _run():
                global result
                result = run_research(topic, use_pdf_context=use_pdf)

            thread = threading.Thread(target=_run)
            thread.start()

            import time
            steps = [
                (25, "🌐 Agent 1: Web search in progress..."),
                (45, "📚 Agent 2: Retrieving PDF context..."),
                (65, "✍️  Agent 3: Synthesizing information..."),
                (85, "✅ Agent 4: Fact-checking the draft..."),
            ]
            for pct, msg in steps:
                time.sleep(1.5)
                progress.progress(pct, text=msg)
                if not thread.is_alive():
                    break

            thread.join()
            progress.progress(100, text="✅ Research complete!")

        if result is None:
            st.error("Something went wrong. Please check your API keys.")
        else:
            if result.get("error"):
                st.warning(f"Partial error: {result['error']}")

            # ── Results tabs ─────────────────────────────────────────────────
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "📋 Final Report",
                "✅ Fact-Check Notes",
                "✍️ Draft Synthesis",
                "🌐 Web Results",
                "📚 PDF Context",
            ])

            with tab1:
                st.markdown("## Final Report")
                final = result.get("final_report", "")
                if final:
                    st.markdown(final)
                else:
                    st.info("No final report generated.")

            with tab2:
                st.markdown("## Fact-Check Analysis")
                fc = result.get("fact_check_result", "")
                if fc:
                    st.markdown(fc)
                else:
                    st.info("No fact-check results.")

            with tab3:
                st.markdown("## Synthesis Draft")
                syn = result.get("synthesis", "")
                if syn:
                    st.markdown(syn)
                else:
                    st.info("No synthesis generated.")

            with tab4:
                st.markdown("## Web Search Results")
                web = result.get("web_results", [])
                if web:
                    for i, r in enumerate(web, 1):
                        with st.expander(f"Result {i}"):
                            st.write(r)
                else:
                    st.info("No web results found.")

            with tab5:
                st.markdown("## PDF Knowledge Base Context")
                pdf_ctx = result.get("pdf_context", "")
                if pdf_ctx and pdf_ctx != "No relevant documents found in the knowledge base.":
                    st.markdown(pdf_ctx)
                else:
                    st.info("No PDF context used. Upload PDFs via the sidebar.")
