import unittest.mock
from unittest.mock import patch

import sfa.risk_span.common.rspan_cache as rsc

TEST_LIST = [{'key1': 'rec1'}, {'key2': 'rec2'}]


def test_init():
    cache = rsc.RiskSpanCollection('test_collect', 'test_key', 'test_sort')
    isinstance(cache, rsc.RiskSpanCollection)


@patch('backendcore.data.db_connect.fetch_all', autospec=True,
       return_value=TEST_LIST)
def test_post_fetch(mock_fetch_all):
    """
    Here we are just going to test that _post_fetch is called
    and leaves the data_list a list.
    """
    cache = rsc.RiskSpanCollection('test_post_fetch', 'test_key', 'test_sort')
    # fetch_list will run _post_fetch.
    fetched_list = cache.fetch_list()
    assert isinstance(fetched_list, list)
    assert cache.post_fetch_called
