import geo_data.un_subregion_fields as uncntrflds


def test_get_flds():
    assert isinstance(uncntrflds.get_flds(), dict)


def test_get_fld_names():
    names = uncntrflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = uncntrflds.get_disp_name(uncntrflds.TEST_FLD_NM)
    assert disp_nm == uncntrflds.TEST_FLD_DISP_NM
