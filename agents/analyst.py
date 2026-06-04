from llm.router import get_reasoning_llm


def analyst_agent(state: dict) -> dict:
    research_summary = state["research_summary"]
    all_papers: list[dict] = state.get("all_papers") or []
    plan = state["plan"]

    papers_list = "\n".join(
        f"- {p.get('title', 'Unknown')} ({p.get('year', 'n.d.')}) "
        f"by {', '.join(p.get('authors') or [])}"
        for p in all_papers
        if "error" not in p
    )

    llm = get_reasoning_llm()
    prompt = f"""You are an expert academic analyst performing a rigorous literature analysis.

Research Plan:
{plan}

Research Summary:
{research_summary}

Papers Found:
{papers_list}

Perform a deep analysis covering each section below:

## 1. Key Themes & Patterns
Identify 3-5 major themes that emerge across the literature.

## 2. Research Gaps
What questions remain unanswered? What methodological or conceptual gaps exist?

## 3. Contradictions & Debates
Where do researchers disagree? What are the contested claims?

## 4. Methodological Landscape
What research methods dominate? What is underused?

## 5. Timeline of Developments
How has thinking evolved in this area?

## 6. Most Influential Works
Which papers or researchers appear most foundational?

Be specific, cite paper titles where relevant, and be academically rigorous."""

    analysis = llm.invoke(prompt).content

    themes = _extract_items(analysis, "Key Themes")
    gaps = _extract_items(analysis, "Research Gaps")

    return {"analysis": analysis, "themes": themes, "gaps": gaps}


def _extract_items(text: str, section: str) -> list[str]:
    items: list[str] = []
    in_section = False
    for line in text.splitlines():
        if section.lower() in line.lower() and line.startswith("#"):
            in_section = True
            continue
        if in_section and line.startswith("#"):
            break
        if in_section and line.strip() and line.strip()[0] in "-•*123456789":
            items.append(line.strip().lstrip("-•*1234567890. "))
    return items[:5]
