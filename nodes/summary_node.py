from agent.state import ResearchState

from utils.llm import generate_summary


def summary_node(
    state: ResearchState
) -> ResearchState:

    question = state["question"]

    research_results = state.get(
        "research_results",
        ""
    )

    result = generate_summary(
        question,
        research_results
    )

    return {
        "final_answer": result["answer"],
        "sources": result["sources"]
    }