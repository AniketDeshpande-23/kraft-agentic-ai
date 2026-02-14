from llm.client import llm

def writer_agent(state):
    analysis = state["analysis"]

    prompt = f"""
    Write a professional report based on:

    {analysis}

    Include:
    - Executive summary
    - Key findings
    - Conclusion
    """

    report = llm.invoke(prompt).content
    return {"report": report}
