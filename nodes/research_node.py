from agent.state import ResearchState

from utils.llm import (
    generate_response
)


def research_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    answer = generate_response(
        question
    )

    return {
        "final_answer": answer
    }