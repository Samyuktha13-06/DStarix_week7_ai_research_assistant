from nodes.router_node import router_node


def test_router_returns_valid_route():

    result = router_node({
        "question":
            "What are the latest developments in artificial intelligence?"
    })

    assert "route" in result

    assert result["route"] in {
        "chat",
        "research",
        "tool"
    }