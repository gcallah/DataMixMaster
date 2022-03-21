import pytest
import json

import datasource.data_source as dsrc
import datasource.api_source as asrc

A_GOOD_URL = 'https://www.koukoudata.com/'


def test_good_asrc_init():
    new_as = asrc.ApiSource('A fine name',
                            dsrc.A_KNOWN_CAT_CODE,
                            dsrc.DAILY,
                            A_GOOD_URL)
    assert isinstance(new_as, asrc.ApiSource)


#def test_bad_dsrc_init():
#    with pytest.raises(Exception):
#        new_ds = usrc.TestUrlSource('A fine name',
#                                    dsrc.A_KNOWN_CAT_CODE,
#                                    dsrc.DAILY,
#                                    A_BAD_URL)
