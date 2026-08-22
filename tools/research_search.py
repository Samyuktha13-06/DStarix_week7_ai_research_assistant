# pyrefly: ignore [missing-import]
from langchain_core.tools import tool

from tools.web_search import web_search


@tool
def research_search(
    queries: list[str]
) -> str:
    """
    Search multiple research queries and combine
    the retrieved information into a single result.
    """

    if not queries:

        return (
            "No research queries were provided."
        )

    all_results = []

    for query in queries:

        result = web_search.invoke(
            {
                "query": query
            }
        )

        all_results.append(
            f"Research Query: {query}\n\n"
            f"{result}"
        )

    return "\n\n====================\n\n".join(
        all_results
    )