from agent.graph import (
    build_research_graph
)


def test_research_workflow():

    graph = build_research_graph()

    result = graph.invoke({
        "question":
            "What is artificial intelligence?"
    })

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


def test_chat_workflow():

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


def test_tool_workflow():

    graph = build_research_graph()

    result = graph.invoke({
        "question":
            "125 * 24"
    })

    assert result["route"] == "tool"

    assert result["tool_name"] == "calculator"

    assert result["tool_result"] == "3000"

    assert result["final_answer"] == "3000"