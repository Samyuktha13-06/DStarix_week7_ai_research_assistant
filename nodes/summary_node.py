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

    history = state.get(
        "history",
        []
    )

    result = generate_summary(
        question,
        research_results,
        history
    )

    answer = result["answer"]
    sources = result["sources"]

    if sources:
        sources_list = []
        for s in sources:
            title = s.get("title", "Source").strip()
            url = s.get("url", "").strip()
            if url:
                sources_list.append(f"- [{title}]({url})")
            elif title:
                sources_list.append(f"- {title}")
        
        if sources_list:
            answer += "\n\n### Sources\n" + "\n".join(sources_list)

    return {
        "final_answer": answer,
        "sources": sources
    }