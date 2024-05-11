import pytest
from unittest.mock import patch

from common.api_consts import URL
import datasource.sources.ncei_source as nsrc


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_ncei_source(mock_validate):
    new_nsrc = nsrc.NceiSource(nsrc.get_good_json())
    assert isinstance(new_nsrc, nsrc.NceiSource)


@patch('datasource.data_source.DataSource._validate_flds', return_value=None)
def test_init_ncei_source_missing_url(mock_validate):
    bad_json = nsrc.get_good_json()
    del bad_json[URL]
    with pytest.raises(KeyError):
        new_nsrc = nsrc.NceiSource(bad_json)
