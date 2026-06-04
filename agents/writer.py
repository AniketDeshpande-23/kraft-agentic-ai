from llm.router import get_reasoning_llm


def writer_agent(state: dict) -> dict:
    analysis = state["analysis"]
    research_summary = state["research_summary"]
    all_papers: list[dict] = state.get("all_papers") or []
    task = state["task"]

    citations = _build_citations(all_papers)
    citations_text = "\n".join(f"{i+1}. {c}" for i, c in enumerate(citations))

    llm = get_reasoning_llm()
    prompt = f"""You are an expert academic writer drafting a literature review for a thesis.

Topic: {task}

Research Summary:
{research_summary}

Analysis:
{analysis}

Available References:
{citations_text}

Write a comprehensive, publication-quality **Literature Review** that:

1. Opens with a paragraph contextualising the field and its importance
2. Organises content thematically (not chronologically) using subheadings
3. Synthesises across papers — do not summarise each paper in isolation
4. Uses appropriate hedging language ("suggests", "indicates", "argues")
5. Explicitly identifies 2-3 research gaps that a new thesis would address
6. Closes with a paragraph explaining what original contribution the thesis could make
7. Cites papers inline as (AuthorLastName, Year)
8. Ends with a **References** section in APA format

Target length: 700-1000 words. Write as if submitting to a thesis committee."""

    report = llm.invoke(prompt).content

    return {"report": report, "citations": citations}


def _build_citations(papers: list[dict]) -> list[str]:
    refs: list[str] = []
    for p in papers:
        if "error" in p or not p.get("title"):
            continue
        authors = p.get("authors") or []
        if authors:
            last = authors[0].split()[-1] if authors[0] else "Unknown"
            author_str = f"{last} et al." if len(authors) > 1 else last
        else:
            author_str = "Unknown"
        year = p.get("year") or "n.d."
        url = p.get("url") or ""
        refs.append(f"{author_str} ({year}). {p['title']}. {url}")
    return refs[:15]
