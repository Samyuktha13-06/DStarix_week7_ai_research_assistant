from tools.web_search import web_search


def test_web_search_returns_structured_results():

    results = web_search.invoke(
        {
            "query": "What is artificial intelligence?"
        }
    )

    assert isinstance(
        results,
        list
    )

    if results:

        result = results[0]

        assert isinstance(
            result,
            dict
        )

        assert "title" in result

        assert "url" in result

        assert "content" in result

        assert "source" in result