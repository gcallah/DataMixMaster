import pytest
import json

import datasource.data_source as dsrc
import datasource.url_source as usrc

A_GOOD_URL = 'https://www.koukoudata.com/'

A_BAD_URL = '\\\\^$%^*(&hhiusherh74ha'  # pretty sure this will stay bad!


def test_good_usrc_init():
    new_ds = usrc.TestUrlSource('A fine name',
                                dsrc.A_KNOWN_CAT_CODE,
                                dsrc.DAILY,
                                A_GOOD_URL)
    assert isinstance(new_ds, usrc.UrlSource)


def test_bad_usrc_url_init():
    with pytest.raises(Exception):
        new_ds = usrc.TestUrlSource('A fine name',
                                    dsrc.A_KNOWN_CAT_CODE,
                                    dsrc.DAILY,
                                    A_BAD_URL)
