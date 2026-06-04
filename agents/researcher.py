from concurrent.futures import ThreadPoolExecutor, as_completed

from llm.router import get_research_llm
from tools.arxiv_search import search_arxiv
from tools.semantic_scholar import search_semantic_scholar


def researcher_agent(state: dict) -> dict:
    plan = state["plan"]
    sub_questions: list[str] = state.get("sub_questions") or [state["task"]]

    arxiv_results: list[dict] = []
    s2_results: list[dict] = []

    # Fan-out: parallel search arXiv + Semantic Scholar per sub-question
    with ThreadPoolExecutor(max_workers=6) as ex:
        futures: dict = {}
        for q in sub_questions[:3]:
            futures[ex.submit(search_arxiv, q, 5)] = ("arxiv", q)
            futures[ex.submit(search_semantic_scholar, q, 5)] = ("s2", q)

        for fut in as_completed(futures, timeout=60):
            source, _ = futures[fut]
            try:
                results = fut.result()
                if source == "arxiv":
                    arxiv_results.extend(results)
                else:
                    s2_results.extend(results)
            except Exception:
                pass

    # Deduplicate across sources by normalised title prefix
    seen: set[str] = set()
    all_papers: list[dict] = []
    for p in arxiv_results + s2_results:
        if "error" in p:
            continue
        key = (p.get("title") or "")[:60].lower()
        if key and key not in seen:
            seen.add(key)
            all_papers.append(p)

    papers_text = _format_papers(all_papers[:15])

    # Perplexity (or fallback) synthesises papers + adds live web context
    llm = get_research_llm()
    prompt = f"""You are an expert academic researcher conducting a systematic literature review.

Research Plan:
{plan}

Papers retrieved from arXiv and Semantic Scholar:
{papers_text}

Tasks:
1. Synthesise the key findings across these papers
2. Add relevant recent context from your knowledge
3. Identify what these papers collectively say about the research questions
4. Note any seminal works or influential researchers in this area

Write a comprehensive research summary with proper academic context."""

    research_summary = llm.invoke(prompt).content

    return {
        "arxiv_papers": arxiv_results,
        "semantic_papers": s2_results,
        "all_papers": all_papers[:15],
        "research_summary": research_summary,
    }


def _format_papers(papers: list[dict]) -> str:
    lines: list[str] = []
    for i, p in enumerate(papers, 1):
        authors = ", ".join(p.get("authors") or [])
        cites = p.get("citations")
        cite_str = f" | {cites} citations" if cites is not None else ""
        lines.append(
            f"{i}. {p.get('title', 'Unknown')} ({p.get('year', 'n.d.')})\n"
            f"   Authors: {authors}{cite_str}\n"
            f"   Source: {p.get('source', '?')}\n"
            f"   {(p.get('abstract') or '')[:300]}...\n"
        )
    return "\n".join(lines) if lines else "No papers retrieved."
