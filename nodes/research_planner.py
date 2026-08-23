import json

# pyrefly: ignore [missing-import]
from groq import Groq

from utils.config import (
    GROQ_API_KEY
)


client = Groq(
    api_key=GROQ_API_KEY
)


MODEL_NAME = "openai/gpt-oss-120b"


def generate_research_queries(
    question: str,
    history: list = None
) -> list[str]:

    history_text = ""
    if history:
        conversation = []
        for message in history:
            if message.type == "human":
                conversation.append(f"User: {message.content}")
            elif message.type == "ai":
                conversation.append(f"Assistant: {message.content}")
        history_text = "\n".join(conversation)

    prompt = f"""
You are a research planning assistant.

Given the user's research question and the previous conversation history, generate
3 focused search queries that can be used to gather reliable information from the web.

The queries should cover different aspects of the question and resolve any contextual
references (e.g. pronouns like "it", "this", or "the first one") using the conversation history.

Return ONLY a valid JSON array of strings.
"""

    if history_text:
        prompt += f"""
Previous conversation history:
{history_text}
"""

    prompt += f"""
Research question:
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
        max_tokens=300
    )

    content = (
        response
        .choices[0]
        .message
        .content
    )

    try:

        queries = json.loads(
            content
        )

        if isinstance(
            queries,
            list
        ):

            return [
                str(query)
                for query in queries
            ]

    except json.JSONDecodeError:

        pass

    return [
        question
    ]