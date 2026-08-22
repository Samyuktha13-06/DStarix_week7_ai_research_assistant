from agent.state import ResearchState

from nodes.research_planner import (
    generate_research_queries
)


def planner_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    queries = generate_research_queries(
        question
    )

    return {
        "research_queries": queries
    }