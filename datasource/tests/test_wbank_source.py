
"""
World Bank API handler.
"""
import pytest

import datasource.data_source as dsrc
import datasource.wbank_source as wsrc

TEST_COUNTRY = 'TEST'
TEST_INDICATOR = 'T.E.S.T'
good_wsrc_json = dsrc.GOOD_DSRC_JSON.copy()
good_wsrc_json[wsrc.COUNTRY] = TEST_COUNTRY
good_wsrc_json[wsrc.INDICATOR] = TEST_INDICATOR


def test_good_wsrc_init():
    new_ws = wsrc.WBankSource(good_wsrc_json)
    assert isinstance(new_ws, wsrc.WBankSource)
