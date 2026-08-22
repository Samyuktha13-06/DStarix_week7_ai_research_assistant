from tools.research_search import (
    research_search
)


def test_research_search_exists():

    assert research_search is not None


def test_research_search_name():

    assert (
        research_search.name
        == "research_search"
    )


def test_research_search_description():

    assert (
        "multiple research queries"
        in research_search.description
    )