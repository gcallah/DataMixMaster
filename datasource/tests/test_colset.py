"""
Tests for collections of columns.
"""

import pytest

import json

import datasource.colset as colset
import datasource.col as col
from datasource.tests.test_col import TEST_COL, TEST_COL2

BAD_COLS = ['foo', 3.14, 'all wrong']
BAD_COL = 'Not a col!!'


def create_test_colset():
    return colset.ColSet([TEST_COL])


def test_good_init():
    col_set = create_test_colset()
    # assert the constructor worked:
    assert isinstance(col_set, colset.ColSet)


def test_bad_init():
    with pytest.raises(TypeError):
        colset.ColSet(BAD_COLS)


def test_add_good_col():
    col_set = create_test_colset()
    col_set.add_col(TEST_COL2)
    assert TEST_COL2 in col_set


def test_add_bad_col():
    col_set = create_test_colset()
    with pytest.raises(TypeError):
        col_set.add_col(BAD_COL)


def test_iter():
    """
    Contract: iterating gives us back Col objects.
    """
    col_set = create_test_colset()
    col_set.add_col(TEST_COL2)
    for colmn in col_set:
        assert isinstance(colmn, col.Col)

def test_to_json():
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    col_set = create_test_colset()
    json_str = json.dumps(col_set.to_json())
    assert(isinstance(json_str, str))
