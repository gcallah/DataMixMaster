
"""
World Bank API handler.
"""
from unittest.mock import patch
import pytest

import datasource.data_source as dsrc
import datasource.sources.wbank_source as wsrc


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
@patch('geo_data.country_query.exists', return_value=True)
def test_good_wsrc_init(mock_validate, mock_country_exist):
    new_ws = wsrc.WBankSource(wsrc.good_wsrc_json)
    assert isinstance(new_ws, wsrc.WBankSource)


def test_bad_wsrc_init():
    with pytest.raises(KeyError):
        new_ws = wsrc.WBankSource(wsrc.bad_wsrc_json)
