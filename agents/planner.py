from llm.router import get_reasoning_llm


def planner_agent(state: dict) -> dict:
    task = state["task"]
    llm = get_reasoning_llm()

    prompt = f"""You are a research planning expert for academic thesis work.

Task: {task}

Break this into exactly 3-5 focused research sub-questions for a systematic literature review.
Then list 3-5 key search terms for academic databases (arXiv, Semantic Scholar).

Output format — follow exactly:

## Research Sub-Questions
1. [question]
2. [question]
3. [question]

## Search Terms
- [term]
- [term]
- [term]

## Research Strategy
[2-3 sentence overview of the approach and what the literature review will cover]"""

    plan = llm.invoke(prompt).content

    # Extract sub-questions for parallel search
    sub_questions: list[str] = []
    in_qs = False
    for line in plan.splitlines():
        if "Sub-Questions" in line:
            in_qs = True
            continue
        if in_qs and line.strip() and line.strip()[0].isdigit():
            q = line.strip().split(".", 1)[-1].strip()
            if q:
                sub_questions.append(q)
        elif in_qs and line.startswith("#"):
            break

    return {"plan": plan, "sub_questions": sub_questions or [task]}
