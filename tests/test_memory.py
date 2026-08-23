from memory.conversation_memory import (
    ConversationMemory
)


def test_memory_stores_messages():

    memory = ConversationMemory()

    session_id = "test-session"

    memory.add_user_message(
        session_id,
        "What is AI?"
    )

    memory.add_ai_message(
        session_id,
        "AI is artificial intelligence."
    )

    history = memory.get_history(
        session_id
    )

    assert len(history) == 2

    assert history[0].content == "What is AI?"

    assert history[1].content == (
        "AI is artificial intelligence."
    )


def test_memory_sessions_are_separate():

    memory = ConversationMemory()

    memory.add_user_message(
        "session-1",
        "Hello"
    )

    memory.add_user_message(
        "session-2",
        "Hi"
    )

    assert len(
        memory.get_history("session-1")
    ) == 1

    assert len(
        memory.get_history("session-2")
    ) == 1


def test_memory_clear():

    memory = ConversationMemory()

    memory.add_user_message(
        "session-1",
        "Hello"
    )

    memory.clear(
        "session-1"
    )

    assert memory.get_history(
        "session-1"
    ) == []