from agent.graph import (
    build_research_graph
)


def test_research_graph():

    graph = build_research_graph()

    result = graph.invoke(
        {
            "question":
                "What is artificial intelligence?"
        }
    )

    assert (
        "research_queries"
        in result
    )

    assert (
        "research_results"
        in result
    )

    assert len(
        result["research_queries"]
    ) > 0

    assert len(
        result["research_results"]
    ) > 0