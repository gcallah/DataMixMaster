import geo_data.un_subregion_fields as unsregflds


def test_get_flds():
    assert isinstance(unsregflds.get_flds(), dict)


def test_get_fld_names():
    names = unsregflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = unsregflds.get_disp_name(unsregflds.TEST_FLD_NM)
    assert disp_nm == unsregflds.TEST_FLD_DISP_NM
