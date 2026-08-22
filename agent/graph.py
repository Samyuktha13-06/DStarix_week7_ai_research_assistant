# pyrefly: ignore [missing-import]
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent.state import ResearchState

from nodes.planner_node import (
    planner_node
)

from nodes.search_node import (
    search_node
)

from nodes.summary_node import (
    summary_node
)


def build_research_graph():

    graph = StateGraph(
        ResearchState
    )

    graph.add_node(
        "planner",
        planner_node
    )

    graph.add_node(
        "search",
        search_node
    )

    graph.add_node(
        "summary",
        summary_node
    )

    graph.add_edge(
        START,
        "planner"
    )

    graph.add_edge(
        "planner",
        "search"
    )

    graph.add_edge(
        "search",
        "summary"
    )

    graph.add_edge(
        "summary",
        END
    )

    return graph.compile()