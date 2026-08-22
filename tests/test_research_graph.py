from agent.graph import (
    build_research_graph
)


def test_research_graph():

    graph = build_research_graph()

    result = graph.invoke(
        {
            "question":
                "What are the latest developments in artificial intelligence?"
        }
    )

    assert "route" in result

    assert result["route"] == "research"

    assert "research_queries" in result

    assert len(
        result["research_queries"]
    ) > 0

    assert "research_results" in result

    assert len(
        result["research_results"]
    ) > 0

    assert "final_answer" in result

    assert len(
        result["final_answer"]
    ) > 0