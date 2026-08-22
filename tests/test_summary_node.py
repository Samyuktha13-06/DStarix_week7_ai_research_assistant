from nodes.summary_node import summary_node


def test_summary_node():

    state = {
        "question":
            "What is artificial intelligence?",
        "research_results":
            """
            Source: https://example.com

            Artificial intelligence refers to
            computer systems capable of performing
            tasks that normally require human intelligence.
            """
    }

    result = summary_node(state)

    assert "final_answer" in result

    assert isinstance(
        result["final_answer"],
        str
    )

    assert len(
        result["final_answer"]
    ) > 0

    assert "sources" in result