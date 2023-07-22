import geo_data.division_fields as dflds


def test_get_flds():
    assert isinstance(dflds.get_flds(), dict)


def test_get_fld_names():
    names = dflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = dflds.get_disp_name(dflds.TEST_FLD_NM)
    assert disp_nm == dflds.TEST_FLD_DISP_NM
