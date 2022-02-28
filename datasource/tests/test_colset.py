"""
Tests for collections of columns.
"""

import pytest
import datasource.colset as colset
from datasource.tests.test_col import TEST_COL, TEST_COL2

BAD_COLS = ['foo', 3.14, 'all wrong']
NOT_A_COL 'rubbish'


def test_good_init():
    col_set = colset.ColSet([TEST_COL])
    # assert the constructor worked:
    assert isinstance(col_set, colset.ColSet)


def test_bad_init():
    with pytest.raises(TypeError):
        colset.ColSet(BAD_COLS)


def test_add_good_col():
    col_set = colset.ColSet([TEST_COL])
    col_set.add_col(TEST_COL2)
    assert col_set.contains(TEST_COL2)
