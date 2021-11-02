
import data.fred as fred


def test_add_data_source():
    fred.add_data_source(name='test', stype='1M', series_id='test_series_id',
                         domain_type='test_domain_type')
