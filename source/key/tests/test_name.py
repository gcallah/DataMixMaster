from source.common import (
    TIME_SERIES, YEARLY, MONTHLY, DAILY, GEOGRAPHIC,
    POSTAL_CODE, AGE
)
from source.key.name import get_common_pk_nm, _TYPE_TO_PRIMARY_KEY


def test_yearly_time_series():
    """
    Test that a yearly time series DataSet gets the pk name it should have.
    """
    pk_nm = get_common_pk_nm(TIME_SERIES, f'2{YEARLY}')
    assert pk_nm == _TYPE_TO_PRIMARY_KEY[(TIME_SERIES, YEARLY)]


def test_monthly_time_series():
    """
    Test that a monthly time series DataSet gets the pk name it should have.
    """
    pk_nm = get_common_pk_nm(TIME_SERIES, f'3{MONTHLY}')
    assert pk_nm == _TYPE_TO_PRIMARY_KEY[(TIME_SERIES, MONTHLY)]


def test_daily_time_series():
    """
    Test that a daily time series DataSet gets the pk name it should have.
    """
    pk_nm = get_common_pk_nm(TIME_SERIES, f'7{DAILY}')
    assert pk_nm == _TYPE_TO_PRIMARY_KEY[(TIME_SERIES, DAILY)]


def test_postal_code():
    """
    Test that a daily time series DataSet gets the pk name it should have.
    """
    pk_nm = get_common_pk_nm(GEOGRAPHIC, POSTAL_CODE)
    assert pk_nm == _TYPE_TO_PRIMARY_KEY[(GEOGRAPHIC, POSTAL_CODE)]


def test_yearly_age():
    """
    Test that a daily time series DataSet gets the pk name it should have.
    """
    pk_nm = get_common_pk_nm(AGE, f'1{YEARLY}')
    assert pk_nm == _TYPE_TO_PRIMARY_KEY[(AGE, YEARLY)]
