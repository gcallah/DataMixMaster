from copy import deepcopy

from unittest.mock import patch
import pytest

import data.data_fmts as dfmt
import data.freq as frq

import datasource.missing_data as md

import report.create_report as crpt
from report.data_set import TEST_DS1

TEST_DSRC_IDS = ['201']
TEST_TITLE = 'Title'
TEST_MISSING_DATA = md.get_default()
TEST_DATA_FMT = dfmt.get_default()
TEST_FREQ = frq.get_default()
TEST_QRY_STR = 'title=Botswana&api_ids=201'


def get_test_dset():
    return deepcopy(TEST_DS1)


@pytest.fixture(scope='function')
def a_dset():
    # We deepcopy it so our changes don't effect the original.
    return get_test_dset()


@patch('report.create_report.fetch_data', autospec=True,
       return_value=get_test_dset())
def test_create_report(mock_fetch_data):
    ret = crpt.create_report(TEST_DSRC_IDS,
                             TEST_TITLE,
                             TEST_MISSING_DATA,
                             TEST_DATA_FMT,
                             TEST_FREQ,
                             TEST_QRY_STR)
    assert isinstance(ret, dict)

