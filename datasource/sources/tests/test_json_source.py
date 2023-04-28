import pytest
from unittest.mock import patch

import datasource.data_source as dsrc
import datasource.sources.json_source as jsrc


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_json_init(mock_cat_exists):
    my_json = dsrc.GOOD_DSRC_JSON.copy()
    new_jsrc = jsrc.JsonSource(my_json)
    assert isinstance(new_jsrc, jsrc.JsonSource)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_json_from_json(mock_cat_exists):
    new_jsrc = jsrc.JsonSource.from_json(dsrc.GOOD_DSRC_JSON)
    assert isinstance(new_jsrc, jsrc.JsonSource)
