from agent.state import ResearchState

from nodes.research_planner import (
    generate_research_queries
)


def planner_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]
    history = state.get("history", [])

    queries = generate_research_queries(
        question,
        history
    )

    return {
        "research_queries": queries
    }