# pyrefly: ignore [missing-import]
from langgraph.graph import (
    StateGraph,
    START,
    END
)
from nodes.memory_node import memory_node
from agent.state import ResearchState
from nodes.memory_update_node import (
    memory_update_node
)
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

    graph.add_node(
        "memory",
        memory_node
    )

    graph.add_node(
        "memory_update",
        memory_update_node
    )

    # START → Memory → Router

    graph.add_edge(
        START,
        "memory"
    )

    graph.add_edge(
        "memory",
        "router"
    )

    # Router → Route (Conditional Edges)

    graph.add_conditional_edges(
        "router",
        route_question,
        {
            "chat": "chat",
            "research": "planner",
            "tool": "tool"
        }
    )

    # Chat → Memory Update

    graph.add_edge(
        "chat",
        "memory_update"
    )

    # Research workflow (Planner → Search → Summary → Memory Update)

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
        "memory_update"
    )

    # Tool → Memory Update

    graph.add_edge(
        "tool",
        "memory_update"
    )

    # Memory Update → END

    graph.add_edge(
        "memory_update",
        END
    )

    return graph.compile()