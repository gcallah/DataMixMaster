import geo_data.country_fields as cflds


def test_get_flds():
    assert isinstance(cflds.get_flds(), dict)


def test_get_fld_names():
    names = cflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = cflds.get_disp_name(cflds.TEST_FLD_NM)
    assert disp_nm == cflds.TEST_FLD_DISP_NM
