from prompts.research_prompt import (
    RESEARCH_SYSTEM_PROMPT
)


def test_research_prompt():

    assert isinstance(
        RESEARCH_SYSTEM_PROMPT,
        str
    )

    assert len(
        RESEARCH_SYSTEM_PROMPT.strip()
    ) > 0

    assert (
        "research assistant"
        in RESEARCH_SYSTEM_PROMPT.lower()
    )