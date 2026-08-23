# pyrefly: ignore [missing-import]
from langchain_core.tools import tool

from tools.web_search import web_search


@tool
def research_search(
    queries: list[str]
) -> list[dict]:
    """
    Search multiple research queries and combine
    the retrieved information into a single result.
    """

    if not queries:

        return []

    all_results = []

    for query in queries:

        results = web_search.invoke(
            {
                "query": query
            }
        )

        if results and isinstance(results, list):
            all_results.extend(results)

    return all_results