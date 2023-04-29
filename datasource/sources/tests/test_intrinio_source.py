from unittest.mock import patch
import pytest

import datasource.sources.intrinio_source as isrc


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_good_isrc_init(mock_cat_exists):
    new_is = isrc.IntrinSource(isrc.GOOD_INTRIN_JSON)
    assert isinstance(new_is, isrc.IntrinSource)


@patch('datasource.data_repos.data_repo.cat_exists', return_value=True)
def test_bad_isrc_no_series_id(mock_cat_exists):
    bad_intrin_json = isrc.GOOD_INTRIN_JSON.copy()
    del bad_intrin_json[isrc.TICKER]
    with pytest.raises(KeyError):
        new_is = isrc.IntrinSource(bad_intrin_json)
