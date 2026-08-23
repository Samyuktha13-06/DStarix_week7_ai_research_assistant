from agent.state import ResearchState

from memory.conversation_memory import (
    conversation_memory
)


def memory_node(
    state: ResearchState
) -> ResearchState:

    session_id = state.get(
        "session_id",
        "default"
    )

    question = state["question"]

    history = conversation_memory.get_history(
        session_id
    )

    return {
        "history": history
    }