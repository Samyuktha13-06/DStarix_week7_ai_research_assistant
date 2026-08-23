from memory.conversation_memory import (
    ConversationMemory
)


def test_complete_conversation_memory():

    memory = ConversationMemory()

    session_id = "research-session"

    memory.add_user_message(
        session_id,
        "What are the applications of AI?"
    )

    memory.add_ai_message(
        session_id,
        "AI is used in healthcare, finance, "
        "education, and transportation."
    )

    history = memory.get_history(
        session_id
    )

    assert len(history) == 2

    assert history[0].type == "human"

    assert history[1].type == "ai"

    assert "healthcare" in (
        history[1].content.lower()
    )