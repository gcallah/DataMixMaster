import hmda.aggr_query as aq
import hmda.flds_descrs as fldsd
from unittest.mock import patch

DATA = aq.AGGR_DATA
QUERY_IS_VALID = 'geo_data.state_query.is_valid'

@patch(QUERY_IS_VALID, return_value=True)
def test_fetch_aggr_data(mock_is_valid_state):
    resp = aq.fetch_aggr_data(states=aq.TEST_STATE,
                              flds=aq.TEST_FLDS)
    assert isinstance(resp, list)


@patch(QUERY_IS_VALID, return_value=True)
def test_fetch_avg_aggr_data(mock_is_valid_state):
    resp = aq.fetch_aggr_data(states=aq.TEST_STATE,
                              flds=[fldsd.TEST_AGGR_FLD])
    assert isinstance(resp, list)
    for year in resp[0][DATA]:
        assert year.get(fldsd.TEST_AGGR_FLD, None) is not None


def test_get_aggr_flds():
    assert isinstance(aq.get_aggr_flds(), list)
