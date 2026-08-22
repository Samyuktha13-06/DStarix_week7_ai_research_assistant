# pyrefly: ignore [missing-import]
from langgraph.graph import (
    StateGraph,
    START,
    END
)

from agent.state import ResearchState
from nodes.chat_node import (
    chat_node
)
from nodes.tool_node import (
    tool_node
)
from nodes.router_node import (
    router_node
)

from nodes.planner_node import (
    planner_node
)

from nodes.search_node import (
    search_node
)

from nodes.summary_node import (
    summary_node
)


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

    # -----------------------------
    # Nodes
    # -----------------------------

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
    
    
    # -----------------------------
    # Start → Router
    # -----------------------------

    graph.add_edge(
        START,
        "router"
    )

    # -----------------------------
    # Router → Research
    # -----------------------------

    graph.add_conditional_edges(
    "router",
    route_question,
    {
        "chat": "chat",
        "research": "planner",
         "tool": "tool"
    }
)

    graph.add_edge(
    "chat",
    END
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

    # -----------------------------
    # Research Pipeline
    # -----------------------------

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