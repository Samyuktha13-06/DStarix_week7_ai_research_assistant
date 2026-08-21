from typing import TypedDict, List

class ResearchState(TypedDict, total=False):
    #original question asked by the user
    question: str

    #question after query rewriting
    rewritten_query: str

    #information retrieved from research tools
    retrieved_information: List[str]


    #sources used during research
    sources: List[str]

    #processed information
    processed_information: str

    #final summarized response
    summary: str

    # final response returned to the user
    final_answer: str
