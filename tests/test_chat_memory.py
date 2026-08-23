from agent.state import ResearchState
from nodes.chat_node import chat_node
# pyrefly: ignore [missing-import]
from langchain_core.messages import (
    HumanMessage,
    AIMessage
)


def test_chat_node_uses_history():

    state: ResearchState = {

        "question":
            "What are its applications?",

        "history": [

            HumanMessage(
                content="What is artificial intelligence?"
            ),

            AIMessage(
                content=
                "Artificial intelligence is the simulation "
                "of human intelligence by machines."
            )
        ]
    }

    result = chat_node(
        state
    )

    assert "final_answer" in result

    assert len(
        result["final_answer"]
    ) > 0