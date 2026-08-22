from agent.graph import build_research_graph


def test_chat_route():

    graph = build_research_graph()

    result = graph.invoke({
        "question":
            "Hello, how are you?"
    })

    assert result["route"] == "chat"

    assert "final_answer" in result

    assert len(
        result["final_answer"]
    ) > 0