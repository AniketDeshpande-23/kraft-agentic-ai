from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.planner import planner_agent
from agents.researcher import researcher_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent
from agents.critic import critic_agent


class AgentState(TypedDict, total=False):
    # Input
    task: str

    # Planner
    plan: str
    sub_questions: list

    # Researcher (parallel arXiv + Semantic Scholar fan-out)
    arxiv_papers: list
    semantic_papers: list
    all_papers: list
    research_summary: str

    # Analyst
    analysis: str
    themes: list
    gaps: list

    # Writer
    report: str
    citations: list

    # Critic
    review: str


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("planner", planner_agent)
    graph.add_node("researcher", researcher_agent)
    graph.add_node("analyst", analyst_agent)
    graph.add_node("writer", writer_agent)
    graph.add_node("critic", critic_agent)

    graph.set_entry_point("planner")
    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "analyst")
    graph.add_edge("analyst", "writer")
    graph.add_edge("writer", "critic")
    graph.add_edge("critic", END)

    return graph.compile()
