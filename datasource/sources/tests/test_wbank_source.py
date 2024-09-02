
"""
World Bank API handler.
"""
from unittest.mock import patch

from test_common.patch_locs import CAT_EXISTS

import pytest

import datasource.data_source as dsrc
import datasource.sources.wbank_source as wsrc


@patch(CAT_EXISTS, return_value=True)
@patch('geo_data.country_query.exists', return_value=True)
def test_good_wsrc_init(mock_cat_exists, mock_country_exist):
    new_ws = wsrc.WBankSource(wsrc.good_wsrc_json)
    assert isinstance(new_ws, wsrc.WBankSource)


def test_bad_wsrc_init():
    with pytest.raises(KeyError):
        new_ws = wsrc.WBankSource(wsrc.bad_wsrc_json)
