
"""
Test suite for the col module.
"""

import pytest
import random

import datasource.col as col

TEST_NM = 'test_nm'
TEST_COL = col.Col(TEST_NM, col.FLOAT64)
TEST_COL2 = col.Col(TEST_NM + '2', col.FLOAT64)


def test_get_valid_types():
    """
    The return should be a list, and we always should have at least
    one valid type.
    """
    types = col.get_valid_types()
    assert(isinstance(types, list))
    assert(len(types) > 0)


def test_is_valid_type():
    # We'd better hope "BAD TYPE!!!!" is never a valid type!
    assert(col.is_valid_type("BAD TYPE!!!!") is False)
    good_type = random.choice(col.get_valid_types())
    assert(col.is_valid_type(good_type) is True)


def test_hash():
    """
    Cols promise to be hashable.
    Just calling hash() is OK here: if they aren't,
    this will blow up!
    """
    hash(TEST_COL)


def test_from_json():
    """
    We are testing a class method: the return should be a Col object.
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


def test_set_bad_type():
    """
    Is a junk type rejected?
    """
    with pytest.raises(TypeError):
        TEST_COL.set_type("Blah blah blah")


def test_set_good_type():
    """
    Is a good type not rejected?
    If it is, this will blow up.
    """
    good_type = random.choice(col.get_valid_types())
    TEST_COL.set_type(good_type)


def test_retype():
    """
    I don't want to passing data frames into this test suite, so for now we
    can't really test this.
    """
    pass
