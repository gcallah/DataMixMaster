import hmda.aggr_query as aq


def test_fetch_aggrs():
    assert isinstance(aq.fetch_aggrs(aq.TEST_FLDS), list)
