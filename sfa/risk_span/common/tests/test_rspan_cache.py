import sfa.risk_span.common.rspan_cache as rsc

TEST_LIST = [1, 2, 3, 4]


def test_init():
    cache = rsc.RiskSpanCollection('test_collect', 'test_key', 'test_sort')
    isinstance(cache, rsc.RiskSpanCollection)


def test_post_fetch():
    """
    Here we are just going to test that _post_fetch runs, and leaves our list
    as a list.
    """
    cache = rsc.RiskSpanCollection('test_post_fetch', 'test_key', 'test_sort')
    cache._set_list(TEST_LIST)
    # fetch_list will run _post_fetch.
    fetched_list = cache.fetch_list()
    assert isinstance(fetched_list, list)
