import templates.templ_fields as tflds


def test_get_flds():
    assert isinstance(tflds.get_flds(), dict)


def test_get_fld_names():
    names = tflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = tflds.get_disp_name(tflds.TEST_FLD_NM)
    assert disp_nm == tflds.TEST_FLD_DISP_NM
