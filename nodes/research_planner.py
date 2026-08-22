import json

# pyrefly: ignore [missing-import]
from groq import Groq

from utils.config import (
    GROQ_API_KEY
)


client = Groq(
    api_key=GROQ_API_KEY
)


MODEL_NAME = "openai/gpt-oss-20b"


def generate_research_queries(
    question: str
) -> list[str]:

    prompt = f"""
You are a research planning assistant.

Given the user's research question, generate
3 focused search queries that can be used to
gather reliable information from the web.

The queries should cover different aspects
of the question.

Return ONLY a valid JSON array of strings.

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