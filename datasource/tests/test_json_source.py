import pytest

import datasource.json_source as jsrc
import datasource.data_source as dsrc
from datasource.tests.test_data_source import GOOD_DSRC_JSON

bad_json = GOOD_DSRC_JSON.copy()
bad_json[jsrc.HDR_LINE_NO] = {}  # any non-int will do!


def test_json_init():
    my_json = GOOD_DSRC_JSON.copy()
    my_json[jsrc.HDR_LINE_NO] = 4  # any int will do![jsrc.
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


def test_json_bad_init():
    with pytest.raises(TypeError):
        new_jsrc = jsrc.JsonSource(bad_json)


def test_json_from_json():
    new_jsrc = jsrc.JsonSource.from_json(GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)


def test_json_bad_from_json():
    with pytest.raises(TypeError):
        new_jsrc = jsrc.JsonSource.from_json(bad_json)
    
