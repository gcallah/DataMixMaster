import ETL.dsrc_fields as dflds


def test_get_flds():
    flds = dflds.get_flds()
    assert isinstance(flds, dict)
    assert len(flds) > 0


def test_get_fld_names():
    fld_nms = dflds.get_fld_names()
    assert isinstance(fld_nms, list)
    assert len(fld_nms) > 0


def test_get_disp_name():
    assert dflds.get_disp_name(dflds.ADD) == dflds.ADD
