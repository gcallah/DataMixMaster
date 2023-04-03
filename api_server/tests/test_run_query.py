from copy import deepcopy

import pytest

import api_server.run_query as rq

from datasource.sort_order import DESC

from report.data_set import TEST_DS1

START_DATE = '2022/01/01'
END_DATE = '2022/02/01'


@pytest.fixture(scope='function')
def a_dset():
    # We deepcopy it so our changes don't effect the original.
    return deepcopy(TEST_DS1)


def test_set_date_range(a_dset):
    rq._set_date_range(a_dset, START_DATE, END_DATE)
    assert a_dset.get_start_date() == START_DATE
    assert a_dset.get_end_date() == END_DATE


def test_set_sort_order(a_dset):
    rq._set_sort_order(a_dset, DESC)
    assert a_dset.get_sort_order() == DESC
