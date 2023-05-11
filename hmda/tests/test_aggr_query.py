import hmda.aggr_query as aq


def test_fetch_aggrs():
    assert isinstance(aq.fetch_aggrs(states=aq.TEST_STATE,
                      flds=aq.TEST_FLDS), list)


def test_get_aggr_flds():
    assert isinstance(aq.get_aggr_flds(), list)
