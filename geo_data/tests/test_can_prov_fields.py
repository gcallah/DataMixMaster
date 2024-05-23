import geo_data.can_prov_fields as cpflds


def test_get_flds():
    assert isinstance(cpflds.get_flds(), dict)


def test_get_fld_names():
    names = cpflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = cpflds.get_disp_name(cpflds.TEST_FLD_NM)
    assert disp_nm == cpflds.TEST_FLD_DISP_NM
