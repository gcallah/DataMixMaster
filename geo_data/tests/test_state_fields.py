import geo_data.state_fields as sflds


def test_get_flds():
    assert isinstance(sflds.get_flds(), dict)


def test_get_fld_names():
    names = sflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = sflds.get_disp_name(sflds.TEST_FLD_NM)
    assert disp_nm == sflds.TEST_FLD_DISP_NM
