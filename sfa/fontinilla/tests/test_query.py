from copy import deepcopy

import pytest

import sfa.fontinilla.query as qry


def get_index_vals():
    return deepcopy(qry.TEST_INDEX_VALS)


def add_test_index_vals():
    return qry.add(get_index_vals())


# @pytest.fixture(scope='function')
# def temp_index_vals():
#      ret = qry.add(index_vals_dict)
#      yield ret
#      del_test_item(qry.TEST_DATE)


# @pytest.fixture(scope='function')
# def new_index_vals():
#     """
#     Creates a entry, but does not delete it after test runs.
#     """
#     return add_test_index_vals()


def test_main():
    assert qry.main() == 0


# def test_fetch_list(temp_index_vals):
#     index_vals = qry.fetch_list()
#     assert isinstance(index_vals, list)
#     assert len(index_vals) > 0
# 
# 
# def test_fetch_dict(temp_index_vals):
#     index_vals = qry.fetch_dict()
#     assert isinstance(index_vals, dict)
#     assert len(index_vals) > 0
# 
# 
# def test_fetch_by_key(temp_index_vals):
#     entry = qry.fetch_by_key(qry.TEST_DATE)
#     assert entry[qry.CODE] == qry.TEST_DATE
# 
# 
# def test_fetch_by_key_not_there():
#     assert qry.fetch_by_key('A Very Unlikely Term') is None
