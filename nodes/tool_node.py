from agent.state import ResearchState

from tools.calculator import calculator


def tool_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    expression = question

    result = calculator(
        expression
    )

    return {
        "tool_name": "calculator",
        "tool_input": expression,
        "tool_result": result,
        "final_answer": result
    }