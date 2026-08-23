from agent.graph import build_research_graph


def test_end_to_end_research_workflow():

    graph = build_research_graph()

    result = graph.invoke(
        {
            "session_id": "e2e-research-test",
            "question": (
                "What is artificial intelligence "
                "and what are its major applications?"
            )
        }
    )

    assert result is not None

    assert "final_answer" in result

    assert result["final_answer"]

    assert len(
        result["final_answer"]
    ) > 0