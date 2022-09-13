import json
import pytest

import datasource.multi_col_date as mcd

TEST_DAY_COL_NM = 'day'
TEST_MON_COL_NM = 'month'
NOT_A_VALID_DATE_PART = 'Not a valid date part'

GOOD_DAY_COL_DESCR = mcd.ColDescr(mcd.DAY, TEST_DAY_COL_NM, '%d')
GOOD_MON_COL_DESCR = mcd.ColDescr(mcd.MONTH, TEST_MON_COL_NM, '%m')

GOOD_MULTI_COL_DATE = mcd.MultiColDate([GOOD_DAY_COL_DESCR, GOOD_MON_COL_DESCR])


def test_is_valid_date_part():
    assert mcd.is_valid_date_part(mcd.get_sample_date_part())


def test_is_not_valid_date_part():
    assert not mcd.is_valid_date_part(NOT_A_VALID_DATE_PART)


def test_is_valid_fmt_part():
    date_part = mcd.get_sample_date_part()
    fmt = mcd.get_sample_date_fmt(date_part)
    assert mcd.is_valid_fmt_part(date_part, fmt)


def test_is_not_valid_fmt_part():
    assert not mcd.is_valid_date_part('Not a valid format part')


def test_col_descr_init():
    date_part = mcd.get_sample_date_part()
    fmt = mcd.get_sample_date_fmt(date_part)
    col_descr = mcd.ColDescr(date_part, TEST_DAY_COL_NM, fmt)
    assert isinstance(col_descr, mcd.ColDescr)


def test_col_descr_bad_init():
    with pytest.raises(ValueError):
        mcd.ColDescr(mcd.get_sample_date_part(), TEST_DAY_COL_NM,
                     '%not a date format')


def test_col_descr_to_json():
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    json_str = json.dumps(GOOD_DAY_COL_DESCR.to_json())
    assert(isinstance(json_str, str))


def test_bad_multi_col_date_init_no_cols():
    with pytest.raises(ValueError):
        mcd.MultiColDate([])


def test_bad_multi_col_date_init_not_col_descr():
    with pytest.raises(TypeError):
        mcd.MultiColDate([1, 2, 3])


def test_multi_col_date_init():
    multi_col_date = mcd.MultiColDate([GOOD_DAY_COL_DESCR, GOOD_MON_COL_DESCR])
    assert isinstance(multi_col_date, mcd.MultiColDate)


def test_multi_col_date_to_json():
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    mcd = GOOD_MULTI_COL_DATE
    json_str = json.dumps(mcd.to_json())
    assert(isinstance(json_str, str))
