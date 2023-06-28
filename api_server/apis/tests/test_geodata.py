"""
Tests for geo_data... the endpoints themselves are tested in test_endpoints.
"""
import api_server.apis.geodata as gd

TEST_ORIGIN = 'https://www.site.com'
SITE = '/fetch_something'
TOP_KEY = 'Top key'
TEST_FLD_NM = 'fld2'
NOT_TEST_FLD_NM = 'fld1'
NOT_TEST_FLD_VAL = 'some value'

TEST_DICT = {
    TOP_KEY: {
        NOT_TEST_FLD_NM: NOT_TEST_FLD_VAL,
        TEST_FLD_NM: f'{gd.ORIGIN}{SITE}'
    },
}


def test_fill_in_origin():
    ret = gd.fill_in_origin(TEST_ORIGIN, TEST_DICT)
    assert ret[TOP_KEY][TEST_FLD_NM] == TEST_ORIGIN + SITE
    # fields without `ORIGIN` should be unchanged.
    assert ret[TOP_KEY][NOT_TEST_FLD_NM] == NOT_TEST_FLD_VAL


def test_fill_in_no_origin():
    """
    Leave things unchanged if no `origin` is passed in.
    """
    ret = gd.fill_in_origin(None, TEST_DICT)
    assert ret == TEST_DICT
