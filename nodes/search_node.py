from agent.state import ResearchState

from tools.research_search import (
    research_search
)


def search_node(
    state: ResearchState
) -> ResearchState:

    queries = state.get(
        "research_queries",
        []
    )

    result = research_search.invoke(
        {
            "queries": queries
        }
    )

    return {
        "research_results": result
    }