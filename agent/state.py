from typing import TypedDict, List, Dict, Any

# pyrefly: ignore [missing-import]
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

    research_results: List[Dict[str, Any]]

    # Research sources
    sources: List[Dict[str, str]]

    # Tool workflow
    tool_name: str
    tool_input: str
    tool_result: str

    # Final response
    final_answer: str