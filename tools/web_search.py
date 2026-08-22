from tavily import TavilyClient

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
) -> str:
    """
    Search the web for information related
    to a research question.
    """

    response = client.search(
        query=query,
        max_results=5
    )

    results = response.get(
        "results",
        []
    )

    if not results:

        return (
            "No relevant web search results "
            "were found."
        )

    formatted_results = []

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

        formatted_results.append(
            f"Title: {title}\n"
            f"Content: {content}\n"
            f"Source: {url}"
        )

    return "\n\n---\n\n".join(
        formatted_results
    )