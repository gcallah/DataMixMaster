import geo_data.census_tract_fields as ctflds


def test_get_flds():
    assert isinstance(ctflds.get_flds(), dict)


def test_get_fld_names():
    names = ctflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = ctflds.get_disp_name(ctflds.TEST_FLD_NM)
    assert disp_nm == ctflds.TEST_FLD_DISP_NM
