import geo_data.region_fields as rflds


def test_get_flds():
    assert isinstance(rflds.get_flds(), dict)


def test_get_fld_names():
    names = rflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = rflds.get_disp_name(rflds.TEST_FLD_NM)
    assert disp_nm == rflds.TEST_FLD_DISP_NM
