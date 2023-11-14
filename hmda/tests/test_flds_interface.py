
"""
Tests for flds_interface.py.
"""


import hmda.flds_interface as fldsi
import hmda.flds_descrs as fldsd

RANGE_EXAMPLE = fldsd.LTV
NOT_RANGE_EXAMPLE = fldsd.RACE
LTV_0_EXAMPLE = fldsd.LTV_0_DESCR
LTV_SAMPLE = fldsd.LTV_SAMPLE_VALUE
LTV_DISP_NAME_EXAMPLE = fldsd.LTV_DISP_NAME
TEST_RACE_EXAMPLE = fldsd.TEST_RACE
TEST_AGGR_FLD = fldsd.TEST_AGGR_FLD
TEST_RAW_FLD = fldsd.TEST_RAW_FLD


def test_col_hdr_rev_lookup():
    for col_hdr in fldsi.REV_COL_HDR_LOOKUP:
        (fld_nm, choice) = fldsi.col_hdr_rev_lookup(col_hdr)
        assert fldsi.get_col_hdr(fld_nm, choice) == col_hdr


def test_col_hdr_rev_lookup_bad_hdr():
    (fld_nm, choice) = fldsi.col_hdr_rev_lookup('Not a real: column header!')
    assert fld_nm is None
    assert choice is None


def test_get_all_flds():
    assert isinstance(fldsi.get_all_flds(), dict)


def test_get_full_fld():
    assert isinstance(fldsi.get_full_fld(TEST_AGGR_FLD), dict)


def test_is_aggr_fld_type():
    assert fldsi.is_aggr_fld_type(fldsi.get_full_fld(TEST_AGGR_FLD)) is True


def test_is_aggr_fld_type_false():
    assert fldsi.is_aggr_fld_type(fldsi.get_full_fld(TEST_RAW_FLD)) is False


def test_get_raw_flds():
    assert isinstance(fldsi.get_raw_flds(), dict)


def test_get_choice_descr():
    assert fldsi.get_choice_descr(RANGE_EXAMPLE, 0) == LTV_0_EXAMPLE


def test_get_col_hdr():
    name = fldsi.get_col_hdr(RANGE_EXAMPLE, 0)
    assert isinstance(name, str)
    assert LTV_DISP_NAME_EXAMPLE in name
    assert LTV_0_EXAMPLE in name


def test_get_disp_name():
    assert fldsi.get_disp_name(RANGE_EXAMPLE) == LTV_DISP_NAME_EXAMPLE


def test_get_disp_name_no_such_fld():
    assert not fldsi.get_disp_name('This is not a field name!')


def test_get_choice():
    assert isinstance(fldsi.get_choice(NOT_RANGE_EXAMPLE,
                                       TEST_RACE_EXAMPLE), dict)


def test_get_range_choice():
    assert isinstance(fldsi.get_range_choice(RANGE_EXAMPLE, LTV_SAMPLE), int)


def test_is_range_fld():
    assert fldsi.is_range_fld(RANGE_EXAMPLE)


def test_is_not_range_fld():
    assert not fldsi.is_range_fld(NOT_RANGE_EXAMPLE)


def test_get_low_val():
    for choice in fldsi.get_full_choices_dict(RANGE_EXAMPLE):
        assert isinstance(fldsi.get_low_val(RANGE_EXAMPLE, choice),
                          (int, float))


def test_get_low_val_not_range():
    for key in fldsi.get_choices(NOT_RANGE_EXAMPLE):
        assert fldsi.get_low_val(NOT_RANGE_EXAMPLE, key) is None


def test_get_high_val():
    for key in fldsi.get_choices(RANGE_EXAMPLE):
        assert isinstance(fldsi.get_high_val(RANGE_EXAMPLE, key), (int, float))


def test_get_high_val_not_range():
    for key in fldsi.get_choices(NOT_RANGE_EXAMPLE):
        assert fldsi.get_high_val(NOT_RANGE_EXAMPLE, key) is None


def test_is_valid_choice():
    for fld in fldsd.HMDA_FIELDS:
        for choice in fldsi.get_choices(fld):
            assert fldsi.is_valid_choice(fld, choice)


def test_is_not_valid_choice():
    assert not fldsi.is_valid_choice(RANGE_EXAMPLE, 'Not a valid choice!')


def test_get_choices():
    assert isinstance(fldsi.get_choices(RANGE_EXAMPLE), dict)
