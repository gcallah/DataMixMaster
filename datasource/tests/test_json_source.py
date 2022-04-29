import pytest

import datasource.json_source as jsrc
import datasource.data_source as dsrc


def test_json_init():
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


def test_json_from_json():
    new_jsrc = jsrc.JsonSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)
