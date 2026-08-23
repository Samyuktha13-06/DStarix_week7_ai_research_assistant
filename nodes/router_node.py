import json

from agent.state import ResearchState

# pyrefly: ignore [missing-import]
from groq import Groq

from utils.config import GROQ_API_KEY


client = Groq(
    api_key=GROQ_API_KEY
)

MODEL_NAME = "openai/gpt-oss-120b"


def router_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"].strip()

    # --------------------------------
    # Deterministic tool detection
    # --------------------------------

    tool_keywords = [
        "+",
        "-",
        "*",
        "/",
        "%",
        "calculate",
        "compute",
        "multiply",
        "divide",
        "addition",
        "subtraction"
    ]

    if (
        any(
            symbol in question
            for symbol in [
                "+",
                "*",
                "/",
                "%"
            ]
        )
        or any(
            keyword in question.lower()
            for keyword in tool_keywords[5:]
        )
    ):
        return {
            "route": "tool"
        }

    # --------------------------------
    # Simple conversational detection
    # --------------------------------

    chat_keywords = [
        "hello",
        "hi",
        "hey",
        "how are you",
        "good morning",
        "good afternoon",
        "good evening",
        "thanks",
        "thank you",
        "bye"
    ]

    if any(
        phrase in question.lower()
        for phrase in chat_keywords
    ):
        return {
            "route": "chat"
        }

    # --------------------------------
    # LLM-based routing
    # --------------------------------

    prompt = f"""
You are the routing component of an AI research assistant.

Classify the user's request into exactly ONE
of these categories:

chat
research
tool

Use these rules:

chat:
Simple conversation, greetings, casual questions,
or questions that do not require external information.

research:
Questions requiring factual information,
current information, multiple sources,
or web research.

tool:
Requests requiring a calculator or mathematical operation.

Return ONLY JSON:

{{"route": "chat"}}

or

{{"route": "research"}}

or

{{"route": "tool"}}

User question:
{question}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=50
    )

    content = (
        response
        .choices[0]
        .message
        .content
        .strip()
    )

    try:

        result = json.loads(content)

        route = result.get(
            "route",
            "research"
        )

    except json.JSONDecodeError:

        route = "research"

    if route not in {
        "chat",
        "research",
        "tool"
    }:

        route = "research"

    return {
        "route": route
    }