from memory.conversation_memory import (
    ConversationMemory
)


def test_assistant_response_is_stored():

    memory = ConversationMemory()

    session_id = "assistant-test"

    memory.add_user_message(
        session_id,
        "What is AI?"
    )

    memory.add_ai_message(
        session_id,
        "AI stands for artificial intelligence."
    )

    history = memory.get_history(
        session_id
    )

    assert len(history) == 2

    assert history[0].type == "human"

    assert history[1].type == "ai"

    assert (
        history[1].content
        == "AI stands for artificial intelligence."
    )