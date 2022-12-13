
"""
World Bank API handler.
"""
import pytest

import datasource.data_source as dsrc
import datasource.sources.wbank_source as wsrc


def test_good_wsrc_init():
    new_ws = wsrc.WBankSource(wsrc.good_wsrc_json)
    assert isinstance(new_ws, wsrc.WBankSource)


def test_bad_wsrc_init():
    with pytest.raises(KeyError):
        new_ws = wsrc.WBankSource(wsrc.bad_wsrc_json)
