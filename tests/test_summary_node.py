from langchain_core.messages import HumanMessage, AIMessage
from nodes.summary_node import summary_node
from utils.llm import generate_summary


def test_summary_node_legacy():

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


def test_summary_node_generates_from_results():

    state = {
        "question": "What is AI?",
        "research_results": [
            {
                "title": "AI definition",
                "url": "https://example.com/ai",
                "content": "Artificial intelligence (AI) is the intelligence of machines."
            }
        ]
    }

    result = summary_node(state)

    assert "final_answer" in result

    assert "sources" in result

    assert isinstance(result["final_answer"], str)

    assert len(result["final_answer"]) > 0

    assert "https://example.com/ai" in result["final_answer"]

    assert any(s["url"] == "https://example.com/ai" for s in result["sources"])


def test_summary_node_handles_empty_results():

    state = {
        "question": "What is AI?",
        "research_results": []
    }

    result = summary_node(state)

    assert "final_answer" in result

    assert "sources" in result

    assert "No relevant research results" in result["final_answer"]

    assert result["sources"] == []


def test_summary_node_preserves_sources():

    state = {
        "question": "What is AI?",
        "research_results": [
            {
                "title": "Source Alpha",
                "url": "https://alpha.com",
                "content": "Content Alpha"
            },
            {
                "title": "Source Beta",
                "url": "https://beta.com",
                "content": "Content Beta"
            }
        ]
    }

    result = summary_node(state)

    assert len(result["sources"]) == 2

    assert result["sources"][0]["url"] == "https://alpha.com"

    assert result["sources"][1]["url"] == "https://beta.com"


def test_summary_node_uses_conversation_history():

    state = {
        "question": "Explain the first one.",
        "research_results": [
            {
                "title": "Machine Learning",
                "url": "https://ml.com",
                "content": "Machine learning is a subset of AI."
            }
        ],
        "history": [
            HumanMessage(content="What are ML and DL?"),
            AIMessage(content="ML stands for Machine Learning, and DL stands for Deep Learning.")
        ]
    }

    result = summary_node(state)

    assert "final_answer" in result

    assert len(result["final_answer"]) > 0