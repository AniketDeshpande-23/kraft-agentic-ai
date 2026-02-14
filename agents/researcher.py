from llm.client import llm
from tools.web_search import web_search

def researcher_agent(state):
    plan = state["plan"]

    search_result = web_search(plan)

    prompt = f"""
    Using this web search result:

    {search_result}

    Extract useful research insights.
    """

    research = llm.invoke(prompt).content
    return {"research": research}
