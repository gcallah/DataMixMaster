import pytest
from unittest.mock import patch

from test_common.patch_locs import CAT_EXISTS

from common.api_consts import URL
import datasource.sources.ncei_source as nsrc


@patch(CAT_EXISTS, return_value=True)
def test_init_ncei_source(mock_cat_exists):
    new_nsrc = nsrc.NceiSource(nsrc.get_good_json())
    assert isinstance(new_nsrc, nsrc.NceiSource)


@patch(CAT_EXISTS, return_value=True)
def test_init_ncei_source_missing_url(mock_cat_exists):
    bad_json = nsrc.get_good_json()
    del bad_json[URL]
    with pytest.raises(KeyError):
        new_nsrc = nsrc.NceiSource(bad_json)
