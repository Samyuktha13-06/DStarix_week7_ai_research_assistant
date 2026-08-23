from typing import TypedDict, List

from langchain_core.messages import BaseMessage


class ResearchState(TypedDict, total=False):

    # Session
    session_id: str

    # User request
    question: str

    # Conversation history
    history: List[BaseMessage]

    # Routing
    route: str

    # Research workflow
    research_queries: List[str]
    research_results: str

    # Tool workflow
    tool_name: str
    tool_input: str
    tool_result: str

    # Research sources
    sources: List[str]

    # Final response
    final_answer: str