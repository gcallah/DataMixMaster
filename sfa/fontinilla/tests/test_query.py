from copy import deepcopy

import pytest

import sfa.fontinilla.query as qry


def del_test_item(_id):
    """
    Delete by code.
    """
    return qry.delete(_id)


def get_index_vals():
    return deepcopy(qry.TEST_INDEX_VALS)


def add_test_index_vals():
    return qry.add(get_index_vals())


@pytest.fixture(scope='function')
def temp_index_vals():
    ret = qry.add(get_index_vals())
    yield ret
    del_test_item(ret)


def test_main():
    assert qry.main() == 0


def test_fetch_list(temp_index_vals):
    index_list = qry.fetch_list()
    assert isinstance(index_list, list)
    assert len(index_list) > 0


def test_fetch_dict(temp_index_vals):
    index_dict = qry.fetch_dict()
    assert isinstance(index_dict, dict)
    assert len(index_dict) > 0


def test_fetch_by_key(temp_index_vals):
    index = qry.fetch_by_key(temp_index_vals)
    assert index is not None


def test_fetch_by_key_not_there():
    assert qry.fetch_by_key('A Very Unlikely ID') is None


def test_fetch_by_index(temp_index_vals):
    assert qry.fetch_by_index(qry.TEST_INDEX)


def test_fetch_by_index_not_there(temp_index_vals):
    assert not qry.fetch_by_index('Not a good index value')


def test_fetch_time_series(temp_index_vals):
    time_series = qry.fetch_time_series(qry.TEST_INDEX, qry.TEST_FIELD)
    assert isinstance(time_series, dict)
    assert qry.TEST_DATE in time_series
    assert qry.TEST_FIELD in time_series[qry.TEST_DATE]


def test_fetch_time_series_no_such_field(temp_index_vals):
    time_series = qry.fetch_time_series(qry.TEST_INDEX, 'Not a field name')
    assert isinstance(time_series, dict)
    assert len(time_series) == 0


def test_fetch_time_series_no_such_index(temp_index_vals):
    time_series = qry.fetch_time_series('Not an index name', qry.TEST_FIELD)
    assert isinstance(time_series, dict)
    assert len(time_series) == 0
