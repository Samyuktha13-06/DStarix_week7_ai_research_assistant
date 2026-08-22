from nodes.tool_node import tool_node


def test_tool_node():

    result = tool_node({
        "question": "125 * 24"
    })

    assert result["tool_name"] == "calculator"

    assert result["tool_input"] == "125 * 24"

    assert result["tool_result"] == "3000"

    assert result["final_answer"] == "3000"