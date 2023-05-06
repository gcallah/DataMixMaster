
"""
Tests for ltv_ranges.py.
"""


import hmda.flds_interface as flds
import hmda.flds_descrs as flds_dsc

RANGE_EXAMPLE = flds_dsc.LTV
NOT_RANGE_EXAMPLE = flds_dsc.RACE
LTV_0_EXAMPLE = flds_dsc.LTV_0_DESCR
LTV_SAMPLE = flds_dsc.LTV_SAMPLE_CHOICE
LTV_DISP_NAME_EXAMPLE = flds_dsc.LTV_DISP_NAME
TEST_RACE_EXAMPLE = flds_dsc.TEST_RACE


def test_get_flds():
    assert isinstance(flds.get_flds(), dict)


def test_get_choice_descr():
    assert flds.get_choice_descr(RANGE_EXAMPLE, 0) == LTV_0_EXAMPLE


def test_get_col_hdr_nm():
    name = flds.get_col_hdr_nm(RANGE_EXAMPLE, 0)
    assert isinstance(name, str)
    assert LTV_DISP_NAME_EXAMPLE in name
    assert LTV_0_EXAMPLE in name


def test_get_disp_name():
    assert flds.get_disp_name(RANGE_EXAMPLE) == LTV_DISP_NAME_EXAMPLE


def test_get_disp_name_no_such_fld():
    assert not flds.get_disp_name('This is not a field name!')


def test_get_choice():
    assert isinstance(flds.get_choice(NOT_RANGE_EXAMPLE, TEST_RACE_EXAMPLE), dict)


def test_get_range_choice():
    assert isinstance(flds.get_range_choice(RANGE_EXAMPLE, LTV_SAMPLE), int)


def test_is_range_fld():
    assert flds.is_range_fld(RANGE_EXAMPLE)


def test_is_not_range_fld():
    assert not flds.is_range_fld(NOT_RANGE_EXAMPLE)


def test_get_low_val():
    for choice in flds.get_full_choices_dict(RANGE_EXAMPLE):
        assert isinstance(flds.get_low_val(RANGE_EXAMPLE, choice), (int, float))


def test_get_low_val_not_range():
    for key in flds.get_choices(NOT_RANGE_EXAMPLE):
        assert flds.get_low_val(NOT_RANGE_EXAMPLE, key) is None


def test_get_high_val():
    for key in flds.get_choices(RANGE_EXAMPLE):
        assert isinstance(flds.get_high_val(RANGE_EXAMPLE, key), (int, float))


def test_get_high_val_not_range():
    for key in flds.get_choices(NOT_RANGE_EXAMPLE):
        assert flds.get_high_val(NOT_RANGE_EXAMPLE, key) is None


def test_is_valid_choice():
    for fld in flds_dsc.FIELDS:
        for choice in flds.get_choices(fld):
            assert flds.is_valid_choice(fld, choice)


def test_is_not_valid_choice():
    assert not flds.is_valid_choice(RANGE_EXAMPLE, 'Not a valid choice!')


def test_get_choices():
    assert isinstance(flds.get_choices(RANGE_EXAMPLE), dict)
