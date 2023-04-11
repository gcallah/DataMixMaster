import common.form_filler as ff


def test_form():
    assert isinstance(ff.form(ff.TEST_FLD_DESCRIPS), dict)
