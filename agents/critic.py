from llm.client import llm

def critic_agent(state):
    report = state["report"]

    prompt = f"""
    Review the report for accuracy, coherence,
    and completeness. Suggest improvements.
    """

    review = llm.invoke(prompt).content
    return {"review": review}
