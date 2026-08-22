from utils.llm import TOOLS


def test_web_search_registered():

    tool_names = [
        tool["function"]["name"]
        for tool in TOOLS
    ]

    assert "web_search" in tool_names