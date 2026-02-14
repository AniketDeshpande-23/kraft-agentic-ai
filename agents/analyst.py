from llm.client import llm

def analyst_agent(state):
    research = state["research"]

    prompt = f"""
    Analyze the following research findings:

    {research}

    Provide insights, trends, and conclusions.
    """

    analysis = llm.invoke(prompt).content
    return {"analysis": analysis}
