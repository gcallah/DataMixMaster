import geo_data.un_region_fields as unrflds


def test_get_flds():
    assert isinstance(unrflds.get_flds(), dict)


def test_get_fld_names():
    names = unrflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = unrflds.get_disp_name(unrflds.TEST_FLD_NM)
    assert disp_nm == unrflds.TEST_FLD_DISP_NM
