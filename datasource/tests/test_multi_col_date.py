import json
import pytest
from copy import deepcopy

import datasource.multi_col_date as mcd

NOT_A_VALID_DATE_PART = 'Not a valid date part'

TEST_2DIG_YEAR = '20'
TEST_YEAR = '2020'
TEST_MON = '01'
TEST_MON1 = '1'  # we'll have to turn this into '01'
TEST_DAY = '02'
TEST_DAY1 = '2'  # we'll have to turn this into '02'


@pytest.fixture(scope='function')
def mcdate():
    """
    deepcopy just in case a test changes something in the structure!
    """
    return deepcopy(mcd.GOOD_MULTI_COL_DATE)


@pytest.fixture(scope='function')
def mcdate2():
    return deepcopy(mcd.GOOD_MULTI_COL_DATE2)


@pytest.fixture(scope='function')
def test_cols():
    return {mcd.TEST_MON_COL_NM: TEST_MON,
            mcd.TEST_DAY_COL_NM: TEST_DAY,
            mcd.TEST_YR_COL_NM: TEST_YEAR}


@pytest.fixture(scope='function')
def test_cols_mon1():
    return {mcd.TEST_MON_COL_NM: TEST_MON1,
            mcd.TEST_DAY_COL_NM: TEST_DAY,
            mcd.TEST_YR_COL_NM: TEST_YEAR}


@pytest.fixture(scope='function')
def test_cols_day1():
    return {mcd.TEST_MON_COL_NM: TEST_MON,
            mcd.TEST_DAY_COL_NM: TEST_DAY1,
            mcd.TEST_YR_COL_NM: TEST_YEAR}


@pytest.fixture(scope='function')
def test_cols_2dig_year():
    return {mcd.TEST_MON_COL_NM: TEST_MON,
            mcd.TEST_DAY_COL_NM: TEST_DAY,
            mcd.TEST_YR_COL_NM: TEST_2DIG_YEAR}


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


def test_col_descr_from_json():
    date_part = mcd.get_sample_date_part()
    json_dict = {}
    json_dict[mcd.FMT] = mcd.get_sample_date_fmt(date_part)
    json_dict[mcd.COL_NM] = mcd.TEST_DAY_COL_NM
    res = mcd.ColDescr.from_json(date_part, json_dict)
    assert isinstance(res, mcd.ColDescr)


def test_col_descr_init():
    date_part = mcd.get_sample_date_part()
    fmt = mcd.get_sample_date_fmt(date_part)
    col_descr = mcd.ColDescr(date_part, mcd.TEST_DAY_COL_NM, fmt)
    assert isinstance(col_descr, mcd.ColDescr)


def test_col_descr_bad_init():
    with pytest.raises(ValueError):
        mcd.ColDescr(mcd.get_sample_date_part(), mcd.TEST_DAY_COL_NM,
                     '%not a date format')


def test_col_descr_to_json():
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    json_str = json.dumps(mcd.GOOD_DAY_COL_DESCR.to_json())
    assert(isinstance(json_str, str))


def test_bad_multi_col_date_init_no_cols():
    """
    We have to have some columns to format!
    """
    with pytest.raises(ValueError):
        mcd.MultiColDate([])


def test_bad_multi_col_date_init_not_col_descr():
    """
    Test that we reject a list of things that aren't ColDescrs.
    """
    with pytest.raises(TypeError):
        mcd.MultiColDate([1, 2, 3])


def test_multi_col_date_from_json():
    multi_col_date = mcd.MultiColDate.from_json(mcd.GOOD_MULTI_COL_DATE_JSON)
    assert isinstance(multi_col_date, mcd.MultiColDate)


def test_multi_col_date_init():
    multi_col_date = mcd.MultiColDate([mcd.GOOD_DAY_COL_DESCR,
                                       mcd.GOOD_MON_COL_DESCR,
                                       mcd.GOOD_YR_COL_DESCR])
    assert isinstance(multi_col_date, mcd.MultiColDate)


def test_multi_col_to_pd_date(mcdate):
    """
    We assert that if we format the pandas Timestamp
    object correctly, it will match the data we input.
    """
    pd_date = mcdate.multi_col_to_pd_date('2020', TEST_MON, '01')
    assert pd_date.strftime('%Y-%m-%d') == '2020-01-01'


def test_norm_cols_missing_year(mcdate):
    """
    If a required year field is missing, we should raise a ValueError.
    """
    with pytest.raises(ValueError):
        mcdate.norm_cols({mcd.TEST_DAY_COL_NM: TEST_MON,
                               mcd.TEST_MON_COL_NM: TEST_MON})


def test_norm_cols_missing_month(mcdate):
    """
    If a required month field is missing, we should raise a ValueError.
    """
    with pytest.raises(ValueError):
        mcdate.norm_cols({mcd.TEST_DAY_COL_NM: TEST_MON,
                              mcd.TEST_YR_COL_NM: TEST_YEAR})


def test_norm_cols_missing_day(mcdate):
    """
    If a required day field is missing, we should raise a ValueError.
    """
    with pytest.raises(ValueError):
        mcdate.norm_cols({mcd.TEST_MON_COL_NM: TEST_MON,
                               mcd.TEST_YR_COL_NM: TEST_YEAR})


def test_norm_cols_parts_present(mcdate, test_cols):
    """
    If all parts are present, we get a list back.
    """
    ret = mcdate.norm_cols(test_cols)
    assert isinstance(ret, dict)


def test_norm_cols_year_appears(mcdate, test_cols):
    ret = mcdate.norm_cols(test_cols)
    assert ret[mcd.TEST_YR_COL_NM] == TEST_YEAR


def test_norm_cols_2dig_year_appears(mcdate2, test_cols_2dig_year):
    """
    We want to make sure we expand 2-digit years properly.
    """
    ret = mcdate2.norm_cols(test_cols_2dig_year)
    assert ret[mcd.TEST_YR_COL_NM] == TEST_YEAR


def test_norm_cols_month_appears(mcdate, test_cols):
    ret = mcdate.norm_cols(test_cols)
    assert ret[mcd.TEST_MON_COL_NM] == TEST_MON


def test_norm_cols_month1_appears(mcdate, test_cols_mon1):
    """
    Test that if we get a 1-digit month, we convert it to 2.
    """
    ret = mcdate.norm_cols(test_cols_mon1)
    assert ret[mcd.TEST_MON_COL_NM] == TEST_MON


def test_norm_cols_day_appears(mcdate, test_cols):
    ret = mcdate.norm_cols(test_cols)
    assert ret[mcd.TEST_DAY_COL_NM] == TEST_DAY


def test_norm_cols_day1_appears(mcdate, test_cols_day1):
    """
    Test that if we get a 1-digit day, we convert it to 2.
    """
    ret = mcdate.norm_cols(test_cols_day1)
    assert ret[mcd.TEST_DAY_COL_NM] == TEST_DAY


def test_multi_col_date_to_json(mcdate):
    """
    If the JSON ain't valid, dumps() will throw an exception.
    """
    json_str = json.dumps(mcdate.to_json())
    assert(isinstance(json_str, str))
