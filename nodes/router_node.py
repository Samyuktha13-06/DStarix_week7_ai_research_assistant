import json

from agent.state import ResearchState

# pyrefly: ignore [missing-import]
from groq import Groq

from utils.config import GROQ_API_KEY


client = Groq(
    api_key=GROQ_API_KEY
)

MODEL_NAME = "openai/gpt-oss-20b"


def router_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    prompt = f"""
You are the routing component of an AI research assistant.

Classify the user's request into exactly ONE
of the following categories:

- chat
  Use for simple conversational questions that
  do not require external information.

- research
  Use when the question requires factual information,
  current information, multiple sources, or web research.

- tool
  Use when the request requires a specific tool
  or calculation.

Return ONLY valid JSON in this format:

{{
    "route": "chat"
}}

or

{{
    "route": "research"
}}

or

{{
    "route": "tool"
}}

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

        result = json.loads(
            content
        )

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