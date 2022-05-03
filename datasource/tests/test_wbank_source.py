
"""
World Bank API handler.
"""
import pytest

import datasource.data_source as dsrc
import datasource.wbank_source as wsrc


def test_good_wsrc_init():
    new_ws = wsrc.WBankSource(wsrc.good_wsrc_json)
    assert isinstance(new_ws, wsrc.WBankSource)
