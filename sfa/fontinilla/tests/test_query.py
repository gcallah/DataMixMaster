from copy import deepcopy

import pytest

import sfa.fontinilla.query as qry


# def get_sample():
#     return deepcopy(qry.TEST_SAMPLE)
# 
# 
# def add_test_sample():
#     return qry.add(get_sample())
# 
# 
# @pytest.fixture(scope='function')
# def temp_sample():
#     try:  # in case some failed test left it hanging on...
#         del_test_item(qry.TEST_DATE)
#     except Exception:
#         print(f'{qry.TEST_DATE} was not present')
#     sample_dict = deepcopy(qry.TEST_SAMPLE)
#     ret = qry.add(sample_dict)
#     yield ret
#     del_test_item(qry.TEST_DATE)
# 
# 
# @pytest.fixture(scope='function')
# def new_sample():
#     """
#     Creates a entry, but does not delete it after test runs.
#     """
#     return add_test_sample()
# 
# 
# def test_fetch_list(temp_sample):
#     samples = qry.fetch_list()
#     assert isinstance(samples, list)
#     assert len(samples) > 0
# 
# 
# def test_fetch_dict(temp_sample):
#     samples = qry.fetch_dict()
#     assert isinstance(samples, dict)
#     assert len(samples) > 0
# 
# 
# def test_get_choices(temp_sample):
#     choices = qry.get_choices()
#     assert qry.TEST_DATE in choices
# 
# 
# def test_fetch_by_key(temp_sample):
#     entry = qry.fetch_by_key(qry.TEST_DATE)
#     assert entry[qry.CODE] == qry.TEST_DATE
# 
# 
# def test_fetch_by_key_not_there():
#     assert qry.fetch_by_key('A Very Unlikely Term') is None
