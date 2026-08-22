# pyrefly: ignore [missing-import]
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent.state import ResearchState

from nodes.router_node import router_node
from nodes.chat_node import chat_node
from nodes.planner_node import planner_node
from nodes.search_node import search_node
from nodes.summary_node import summary_node
from nodes.tool_node import tool_node


def route_question(
    state: ResearchState
):

    return state.get(
        "route",
        "research"
    )


def build_research_graph():

    graph = StateGraph(
        ResearchState
    )

    # Nodes

    graph.add_node(
        "router",
        router_node
    )

    graph.add_node(
        "chat",
        chat_node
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

    graph.add_node(
        "tool",
        tool_node
    )

    # START → Router

    graph.add_edge(
        START,
        "router"
    )

    # Router → Route

    graph.add_conditional_edges(
        "router",
        route_question,
        {
            "chat": "chat",
            "research": "planner",
            "tool": "tool"
        }
    )

    # Chat → END

    graph.add_edge(
        "chat",
        END
    )

    # Research workflow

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

    # Tool → END

    graph.add_edge(
        "tool",
        END
    )

    return graph.compile()