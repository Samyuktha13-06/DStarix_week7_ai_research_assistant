from agent.graph import ( build_research_graph)


def test_research_graph():

    graph = build_research_graph()

    result = graph.invoke(
        {
            "question":
            "what is artificial intelligence?"
        }
    )

    assert "final_answer" in result

    assert (
        "artificial intelligence"
        in result["final_answer"].lower()
    )