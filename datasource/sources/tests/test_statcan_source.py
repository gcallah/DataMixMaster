from unittest.mock import patch

from test_common.patch_locs import CAT_EXISTS

import pytest

import datasource.sources.statcan_source as scsrc


@patch(CAT_EXISTS, return_value=True)
def test_good_scsrc_init(mock_cat_exists):
    new_scs = scsrc.StatCanSource(scsrc.GOOD_STATCAN_JSON)
    assert isinstance(new_scs, scsrc.StatCanSource)


@patch(CAT_EXISTS, return_value=True)
def test_bad_scsrc_no_series_id(mock_cat_exists):
    bad_statcan_json = scsrc.GOOD_STATCAN_JSON.copy()
    del bad_statcan_json[scsrc.VECTOR_ID]
    with pytest.raises(KeyError):
        new_scs = scsrc.StatCanSource(bad_statcan_json)
