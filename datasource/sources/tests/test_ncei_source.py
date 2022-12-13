import pytest

from datasource.data_source import URL
import datasource.sources.ncei_source as nsrc


def test_init_ncei_source():
    new_nsrc = nsrc.NceiSource(nsrc.good_ncei_json)
    assert isinstance(new_nsrc, nsrc.NceiSource)


@pytest.mark.skip('Must re-think blank URLs.')
def test_init_ncei_source_missing_url():
    bad_json = nsrc.good_ncei_json
    del bad_json[URL]
    with pytest.raises(KeyError):
        new_nsrc = nsrc.NceiSource(bad_json)
