from agent.state import ResearchState

from utils.llm import generate_response


def chat_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    history = state.get(
        "history",
        []
    )

    # Convert previous conversation
    # into a format understood by the LLM.

    conversation = []

    for message in history:

        if message.type == "human":

            conversation.append(
                f"User: {message.content}"
            )

        elif message.type == "ai":

            conversation.append(
                f"Assistant: {message.content}"
            )

    history_text = "\n".join(
        conversation
    )

    if history_text:

        prompt = f"""
You are a helpful AI assistant.

Use the previous conversation to understand
the user's current question.

Previous conversation:
{history_text}

Current user question:
{question}

Answer naturally and concisely.
"""

    else:

        prompt = f"""
You are a helpful AI assistant.

User question:
{question}

Answer naturally and concisely.
"""

    answer = generate_response(
        prompt
    )

    return {
        "final_answer": answer
    }