from llm.router import get_reasoning_llm


def critic_agent(state: dict) -> dict:
    report = state["report"]
    all_papers: list[dict] = state.get("all_papers") or []

    real_titles = "\n".join(
        f"- {p.get('title', '')}"
        for p in all_papers
        if "error" not in p and p.get("title")
    )

    llm = get_reasoning_llm()
    prompt = f"""You are a rigorous academic peer reviewer and thesis supervisor.

Literature Review to Review:
{report}

Verified Papers (retrieved from arXiv / Semantic Scholar):
{real_titles}

Review on these dimensions:

## Citation Accuracy
Are citations formatted correctly? Flag any cited works NOT in the verified list as potentially hallucinated.

## Argument Quality
Is the narrative coherent? Does it synthesise rather than summarise? Are claims hedged appropriately?

## Coverage
What important aspect of the literature is missing? Are key perspectives absent?

## Thesis Positioning
Is the gap statement clear and compelling? Does the review justify why new research is needed?

## Overall Rating
Excellent / Good / Needs Revision / Major Revision

## Top 3 Actionable Improvements
Provide specific, numbered improvements a student can act on immediately.

Be direct and constructive."""

    review = llm.invoke(prompt).content
    return {"review": review}
