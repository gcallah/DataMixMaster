
"""
World Bank API handler.
"""
import pytest

import datasource.data_source as dsrc
import datasource.wbank_source as wsrc

FAKE_WB_URL = 'https://www.fakeurl.com'


def test_good_wsrc_init():
    new_ws = wsrc.WBankSource('A fine WB name',
                              dsrc.A_KNOWN_CAT_CODE,
                              dsrc.DAILY,
                              FAKE_WB_URL)
    assert isinstance(new_ws, wsrc.WBankSource)


#def test_bad_wsrc_init():
#    with pytest.raises(Exception):
#        new_ds = usrc.TestUrlSource('A fine name',
#                                    dsrc.A_KNOWN_CAT_CODE,
#                                    dsrc.DAILY,
#                                    A_BAD_URL)
