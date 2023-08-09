import pytest
from unittest.mock import patch

from common.api_consts import URL
import datasource.sources.ncei_source as nsrc


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_init_ncei_source(mock_cat_exists):
    new_nsrc = nsrc.NceiSource(nsrc.good_ncei_json)
    assert isinstance(new_nsrc, nsrc.NceiSource)


@patch('api_data.cat_query.cat_exists', return_value=True)
def test_init_ncei_source_missing_url(mock_cat_exists):
    bad_json = nsrc.good_ncei_json
    del bad_json[URL]
    with pytest.raises(KeyError):
        new_nsrc = nsrc.NceiSource(bad_json)
