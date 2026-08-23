from typing import List, Dict, Any

# pyrefly: ignore [missing-import]
from tavily import TavilyClient

# pyrefly: ignore [missing-import]
from langchain_core.tools import tool

from utils.config import (
    TAVILY_API_KEY
)


if not TAVILY_API_KEY:

    raise ValueError(
        "TAVILY_API_KEY is not set. "
        "Please add it to your .env file."
    )


client = TavilyClient(
    api_key=TAVILY_API_KEY
)


@tool
def web_search(
    query: str
) -> List[Dict[str, Any]]:
    """
    Search the web for information related
    to a research question.

    Returns structured search results
    containing title, URL, content, and source.
    """

    response = client.search(
        query=query,
        max_results=3,
        search_depth="advanced"
    )

    results = response.get(
        "results",
        []
    )

    if not results:

        return []

    structured_results = []

    for result in results:

        title = result.get(
            "title",
            "Untitled"
        )

        content = result.get(
            "content",
            ""
        )

        url = result.get(
            "url",
            ""
        )

        structured_results.append({

            "title": title,

            "url": url,

            "content": content,

            "source": url

        })

    return structured_results