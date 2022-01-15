
import unittest.mock as mock
import data.fred as fred


MOCK_API_DB = {
    "0": {

    },
    "1": {

    },
}

TEST_API_NAME = 'test name'
TEST_STYPE = '1M'
TEST_SERIES_ID = 'test series id'
TEST_CAT = 'cat'
TEST_DOMAIN_TYPE = 'test domain type'


@mock.patch('data.json_db.api_db.load_table')
@mock.patch('data.json_db.api_db._overwrite_table')
def test_add_data_source(overwrite_table, load_table):
    """
    Test that we can add a fred datasource to the
    """
    load_table.return_value = MOCK_API_DB
    fred.add_data_source(name=TEST_API_NAME,
                         stype=TEST_STYPE,
                         series_id=TEST_SERIES_ID,
                         cat=TEST_CAT,
                         domain_type=TEST_DOMAIN_TYPE)
    new_db_str = overwrite_table.call_args_list[0].args[1]
    _assert_other_apis_preseved(new_db_str)
    _assert_new_fred_api(new_db_str)


def _assert_other_apis_preseved(new_db_str: str):
    assert "0" in new_db_str
    assert "1" in new_db_str


def _assert_new_fred_api(new_db_str: str):
    assert "2" in new_db_str
    assert TEST_API_NAME in new_db_str
    assert fred.FRED_CITE in new_db_str
    assert fred.FRED_URL in new_db_str
