# pyrefly: ignore [missing-import]
from groq import Groq

from utils.config import (
    GROQ_API_KEY
)

from prompts.research_prompt import (
    RESEARCH_SYSTEM_PROMPT
)

from tools.web_search import (
    web_search
)


if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is not set. "
        "Please add it to your .env file."
    )


client = Groq(
    api_key=GROQ_API_KEY
)


MODEL_NAME = "openai/gpt-oss-120b"


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": (
                "Search the web for information "
                "related to a research question."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "The search query to use "
                            "for finding research information."
                        )
                    }
                },
                "required": [
                    "query"
                ]
            }
        }
    }
]


def generate_response(
    question: str
) -> str:

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": RESEARCH_SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],
        tools=TOOLS,
        tool_choice="auto",
        max_tokens=500
    )

    message = response.choices[0].message

    return message.content or ""


def generate_response_with_tools(
    question: str
):

    import json

    messages = [
        {
            "role": "system",
            "content": RESEARCH_SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": question
        }
    ]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
        max_tokens=500
    )

    message = response.choices[0].message

    # --------------------------------------------------
    # No tool required
    # --------------------------------------------------

    if not message.tool_calls:

        return {
            "answer": message.content or "",
            "sources": []
        }

    # --------------------------------------------------
    # Execute requested tools
    # --------------------------------------------------

    messages.append(
        message
    )

    sources = []

    for tool_call in message.tool_calls:

        if tool_call.function.name == "web_search":

            arguments = json.loads(
                tool_call.function.arguments
            )

            search_query = arguments[
                "query"
            ]

            result = web_search.invoke(
                {
                    "query": search_query
                }
            )

            # Store source information
            if isinstance(result, list):
                for res_dict in result:
                    if isinstance(res_dict, dict):
                        url = res_dict.get("url") or res_dict.get("source")
                        title = res_dict.get("title", "Source")
                        if url:
                            sources.append({
                                "title": title,
                                "url": url
                            })
                tool_content = json.dumps(result)
            else:
                for block in str(result).split("\n\n---\n\n"):
                    lines = block.splitlines()
                    source_url = ""
                    for line in lines:
                        if line.startswith("Source:"):
                            source_url = line.replace("Source:", "").strip()
                    if source_url:
                        sources.append({
                            "title": "Source",
                            "url": source_url
                        })
                tool_content = str(result)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id":
                        tool_call.id,
                    "content":
                        tool_content
                }
            )

    # --------------------------------------------------
    # Ask Groq to synthesize the results
    # --------------------------------------------------

    final_response = (
        client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            max_tokens=700
        )
    )

    final_answer = (
        final_response
        .choices[0]
        .message
        .content
    )

    seen_urls = set()
    deduped_sources = []
    for s in sources:
        url = s.get("url")
        if url not in seen_urls:
            seen_urls.add(url)
            deduped_sources.append(s)

    return {
        "answer": final_answer or "",
        "sources": deduped_sources
    }

def extract_sources(
    research_results
) -> list[dict]:

    if not research_results:
        return []

    sources = []
    seen_urls = set()

    if isinstance(research_results, str):
        for line in research_results.splitlines():
            if line.startswith("Source:"):
                url = line.replace("Source:", "").strip()
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    sources.append({
                        "title": "Source",
                        "url": url
                    })
        return sources

    if isinstance(research_results, list):
        for result in research_results:
            if isinstance(result, dict):
                url = result.get("url") or result.get("source")
                title = result.get("title", "Source")
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    sources.append({
                        "title": title,
                        "url": url
                    })
        return sources

    return []


def generate_summary(
    question: str,
    research_results,
    history: list = None
):

    if not research_results:
        return {
            "answer": "No relevant research results were found to answer the question.",
            "sources": []
        }

    history_text = ""
    if history:
        conversation = []
        for message in history:
            if message.type == "human":
                conversation.append(f"User: {message.content}")
            elif message.type == "ai":
                conversation.append(f"Assistant: {message.content}")
        history_text = "\n".join(conversation)

    # Format structured results if it is a list of dicts
    formatted_results = ""
    if isinstance(research_results, list):
        blocks = []
        for result in research_results:
            if isinstance(result, dict):
                title = result.get("title", "Untitled")
                content = result.get("content", "")[:800]
                url = result.get("url") or result.get("source", "")
                blocks.append(
                    f"Title: {title}\n"
                    f"Content: {content}\n"
                    f"Source: {url}"
                )
        formatted_results = "\n\n---\n\n".join(blocks)
    else:
        formatted_results = str(research_results)

    prompt = f"""
You are an AI research assistant.

Answer the user's research question using
the research information provided below.
"""

    if history_text:
        prompt += f"""
Previous conversation history:
{history_text}
"""

    prompt += f"""
Instructions:

- Synthesize the information from the research.
- Do not simply copy the retrieved text.
- Give a clear and concise answer.
- Organize the answer logically.
- Do not invent information.
- If the research does not contain enough information,
  clearly say so.
- Use only the provided research information.

Research Question:
{question}

Research Information:
{formatted_results}

Provide the final research summary.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content":
                    "You are a reliable research assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=700
    )

    answer = (
        response
        .choices[0]
        .message
        .content
    )

    return {
        "answer": answer or "",
        "sources": extract_sources(
            research_results
        )
    }   