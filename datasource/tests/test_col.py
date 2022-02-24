
"""
Test suite for the col module.
"""

import pytest

import datasource.col as col

TEST_NM = 'test_nm'
TEST_COL = col.Col(TEST_NM, col.FLOAT64)


def test_hash():
    """
    Cols promise to be hashable.
    Just calling hash() is OK here: if they aren't,
    this will blow up!
    """
    hash(TEST_COL)


def test_from_json():
    """
    This is a class method: the return should be a Col object.
    """
    colmn = col.Col.from_json(
        {
            col.NAME: TEST_NM,
            col.COL_TYPE: col.FLOAT64,
            col.DOMAIN: col.DEF_DOMAIN,
            col.FOOTNOTES: "Blah blah blah",
        }
    )
    assert isinstance(colmn, col.Col)

