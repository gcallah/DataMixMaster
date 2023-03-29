"""
Tests for collections of columns.
"""

import pytest

import json

import datasource.colset as colset
import datasource.col as col
from datasource.tests.test_col import TEST_COL, TEST_COL2, TEST_NM

BAD_COLS = ['foo', 3.14, 'all wrong']
BAD_COL = 'Not a col!!'


@pytest.fixture(scope='function')
def col_set():
    return colset.ColSet([TEST_COL])


@pytest.fixture(scope='function')
def col_set2():
    """
    Just created to test the add dunder method.
    """
    return colset.ColSet([TEST_COL])


def test_add(col_set, col_set2):
    assert isinstance(col_set + col_set2, colset.ColSet)


def test_bad_add(col_set):
    with pytest.raises(TypeError):
        col_set + 17


def test_get_col_by_nm(col_set):
    assert isinstance(col_set.get_col_by_nm(TEST_NM), col.Col)


def test_len(col_set):
    assert len(col_set) == 1


def test_str(col_set):
    assert isinstance(str(col_set), str)


def test_repr(col_set):
    assert isinstance(repr(col_set), str)


def test_copy(col_set):
    new_col_set = col_set.copy()
    print(f'{new_col_set=}; {col_set=}')
    assert new_col_set == col_set


def test_get_col_name(col_set):
    assert col_set.get_col_name(0) == TEST_NM


def test_get_col_names(col_set):
    assert TEST_NM in col_set.get_col_names()


def test_contains(col_set):
    assert TEST_COL in col_set


def test_not_contains(col_set):
    assert not TEST_COL2 in col_set


def test_good_init(col_set):
    # assert the constructor worked:
    assert isinstance(col_set, colset.ColSet)


def test_bad_init():
    with pytest.raises(TypeError):
        colset.ColSet(BAD_COLS)


def test_add_good_col(col_set):
    col_set.add_col(TEST_COL2)
    assert TEST_COL2 in col_set


def test_add_bad_col(col_set):
    with pytest.raises(TypeError):
        col_set.add_col(BAD_COL)


def test_iter(col_set):
    """
    Contract: iterating gives us back Col objects.
    """
    col_set.add_col(TEST_COL2)
    for colmn in col_set:
        assert isinstance(colmn, col.Col)

def test_to_json(col_set):
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    json_str = json.dumps(col_set.to_json())
    assert(isinstance(json_str, str))
