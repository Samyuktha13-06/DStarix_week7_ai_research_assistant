from memory.conversation_memory import ConversationMemory


def test_multiple_turns_preserve_order():

    memory = ConversationMemory()

    session_id = "session-1"

    memory.add_user_message(
        session_id,
        "What is artificial intelligence?"
    )

    memory.add_ai_message(
        session_id,
        "AI is the simulation of human intelligence."
    )

    memory.add_user_message(
        session_id,
        "What are its applications?"
    )

    memory.add_ai_message(
        session_id,
        "AI is used in healthcare, finance, and education."
    )

    history = memory.get_history(
        session_id
    )

    assert len(history) == 4

    assert history[0].type == "human"
    assert history[1].type == "ai"
    assert history[2].type == "human"
    assert history[3].type == "ai"

    assert history[0].content == (
        "What is artificial intelligence?"
    )

    assert history[2].content == (
        "What are its applications?"
    )


def test_sessions_are_isolated():

    memory = ConversationMemory()

    memory.add_user_message(
        "session-1",
        "What is AI?"
    )

    memory.add_ai_message(
        "session-1",
        "AI is artificial intelligence."
    )

    memory.add_user_message(
        "session-2",
        "What is machine learning?"
    )

    history_1 = memory.get_history(
        "session-1"
    )

    history_2 = memory.get_history(
        "session-2"
    )

    assert len(history_1) == 2
    assert len(history_2) == 1

    assert history_1[0].content == (
        "What is AI?"
    )

    assert history_2[0].content == (
        "What is machine learning?"
    )


def test_clearing_one_session_does_not_affect_another():

    memory = ConversationMemory()

    memory.add_user_message(
        "session-1",
        "Question from session one"
    )

    memory.add_user_message(
        "session-2",
        "Question from session two"
    )

    memory.clear(
        "session-1"
    )

    assert memory.get_history(
        "session-1"
    ) == []

    assert len(
        memory.get_history("session-2")
    ) == 1


def test_unknown_session_has_empty_history():

    memory = ConversationMemory()

    history = memory.get_history(
        "unknown-session"
    )

    assert history == []