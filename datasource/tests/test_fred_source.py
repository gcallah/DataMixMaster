import pytest
import json

import datasource.fred_source as fsrc


def test_good_usrc_init():
    assert True


#def test_bad_dsrc_init():
#    with pytest.raises(Exception):
#        new_ds = usrc.TestUrlSource('A fine name',
#                                    dsrc.A_KNOWN_CAT_CODE,
#                                    dsrc.DAILY,
#                                    A_BAD_URL)
