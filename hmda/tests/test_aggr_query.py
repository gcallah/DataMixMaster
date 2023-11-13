import hmda.aggr_query as aq
import hmda.flds_descrs as fldsd

DATA = aq.AGGR_DATA


def test_fetch_aggrs():
    assert isinstance(aq.fetch_aggrs(states=aq.TEST_STATE,
                      flds=aq.TEST_FLDS), list)


def test_fetch_aggr_data():
    resp = aq.fetch_aggr_data(states=aq.TEST_STATE,
                          flds=aq.TEST_FLDS)
    assert isinstance(resp, list)


def test_fetch_avg_aggr_data():
    resp = aq.fetch_aggr_data(states=aq.TEST_STATE,
                          flds=[fldsd.TEST_AGGR_FLD])
    assert isinstance(resp, list)
    for year in resp[0][DATA]:
        assert year.get(fldsd.TEST_AGGR_FLD, None) is not None


def test_get_aggr_flds():
    assert isinstance(aq.get_aggr_flds(), list)
