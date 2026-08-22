from typing import TypedDict, List


class ResearchState(TypedDict, total=False):

    # Original user request
    question: str

    # Router decision
    route: str

    # Research workflow
    research_queries: List[str]
    research_results: str

    # Tool workflow
    tool_name: str
    tool_input: str
    tool_result: str

    # Final response
    final_answer: str

    # Research sources
    sources: List[str]