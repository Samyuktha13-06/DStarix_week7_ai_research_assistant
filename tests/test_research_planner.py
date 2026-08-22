from nodes.research_planner import (
    generate_research_queries
)


def test_research_planner_exists():

    assert callable(
        generate_research_queries
    )


def test_research_planner_returns_list():

    result = generate_research_queries(
        "What is artificial intelligence?"
    )

    assert isinstance(
        result,
        list
    )

    assert len(result) > 0

    assert all(
        isinstance(query, str)
        for query in result
    )