from tools.web_search import web_search


def test_web_search_exists():

    assert web_search is not None


def test_web_search_is_langchain_tool():

    assert web_search.name == "web_search"

    assert (
        "Search the web"
        in web_search.description
    )