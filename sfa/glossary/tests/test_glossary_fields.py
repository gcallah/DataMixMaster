import sfa.glossary.glossary_fields as gflds


def test_get_flds():
    assert isinstance(gflds.get_flds(), dict)


def test_get_fld_names():
    names = gflds.get_fld_names()
    assert isinstance(names, list)
    assert len(names) > 0
    for name in names:
        assert isinstance(name, str)


def test_get_disp_name():
    disp_nm = gflds.get_disp_name(gflds.TEST_FLD_NM)
    assert disp_nm == gflds.TEST_FLD_DISP_NM
