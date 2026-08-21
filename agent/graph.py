# pyrefly: ignore [missing-import]
from langgraph.graph import (
    StateGraph, START, END
)

from agent.state import ResearchState

from nodes.research_node import (research_node)



def build_research_graph():

    graph = StateGraph(ResearchState)

    graph.add_node("research", research_node)

    graph.add_edge(START, "research")
    graph.add_edge("research", END)

    return graph.compile()