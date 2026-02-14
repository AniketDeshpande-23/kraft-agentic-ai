from llm.client import llm

def planner_agent(state):
    task = state["task"]

    prompt = f"""
    Create a research plan for the following task:

    {task}

    Provide structured steps.
    """

    plan = llm.invoke(prompt).content
    return {"plan": plan}
