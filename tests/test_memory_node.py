from nodes.memory_node import memory_node


def test_memory_node():

    state = {
        "session_id": "test-session",
        "question": "What is artificial intelligence?"
    }

    result = memory_node(state)

    assert "history" in result

    assert isinstance(
        result["history"],
        list
    )