import pytest
import json

import datasource.data_source as dsrc
import datasource.fred_source as fsrc


def test_good_fsrc_init():
    new_fs = fsrc.FredSource('A fine FRED name',
                             dsrc.A_KNOWN_CAT_CODE,
                             dsrc.DAILY)
    assert isinstance(new_fs, fsrc.FredSource)


#def test_bad_dsrc_init():
#    with pytest.raises(Exception):
#        new_ds = usrc.TestUrlSource('A fine name',
#                                    dsrc.A_KNOWN_CAT_CODE,
#                                    dsrc.DAILY,
#                                    A_BAD_URL)
