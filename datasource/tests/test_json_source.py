import pytest

import datasource.json_source as jsrc
import datasource.data_source as dsrc
from datasource.tests.test_data_source import GOOD_DSRC_JSON


def test_json_init():
    my_json = GOOD_DSRC_JSON.copy()
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


def test_json_from_json():
    new_jsrc = jsrc.JsonSource.from_json(GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)
