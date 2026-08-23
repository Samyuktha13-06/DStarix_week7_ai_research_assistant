from agent.state import ResearchState

from memory.conversation_memory import (
    conversation_memory
)


def memory_update_node(
    state: ResearchState
) -> ResearchState:

    session_id = state.get(
        "session_id",
        "default"
    )

    question = state["question"]

    answer = state.get(
        "final_answer",
        ""
    )

    if question:

        conversation_memory.add_user_message(
            session_id,
            question
        )

    if answer:

        conversation_memory.add_ai_message(
            session_id,
            answer
        )

    return {}
