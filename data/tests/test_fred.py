
import pytest
import data.fred as fred


@pytest.mark.skip("Need to mock db write.")
def test_add_data_source():
    fred.add_data_source(name='test', stype='1M', series_id='test_series_id',
                         cat='test cat', domain_type='test_domain_type')
