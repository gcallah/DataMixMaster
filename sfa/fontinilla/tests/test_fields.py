import sfa.fontinilla.fields as flds


def test_get_flds():
    fields = flds.get_flds()
    assert isinstance(fields, dict)
    # This is an _id indexed data set, so:
    assert flds.OBJ_ID_NM in fields


def test_get_fld_names():
    names = flds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = flds.get_disp_name(flds.TEST_FLD_NM)
    assert disp_nm == flds.TEST_FLD_DISP_NM
