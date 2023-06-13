import geo_data.msa_fields as mflds


def test_get_flds():
    assert isinstance(mflds.get_flds(), dict)


def test_get_fld_names():
    names = mflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = mflds.get_disp_name(mflds.TEST_FLD_NM)
    assert disp_nm == mflds.TEST_FLD_DISP_NM
