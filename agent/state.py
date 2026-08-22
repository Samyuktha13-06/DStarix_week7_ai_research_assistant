from typing import TypedDict, List


class ResearchState(TypedDict, total=False):

    question: str

    research_queries: List[str]

    research_results: str

    final_answer: str

    sources: List[str]