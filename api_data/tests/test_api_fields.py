import api_data.api_fields as aflds


def test_get_flds():
    flds = aflds.get_flds()
    assert isinstance(flds, dict)
    assert len(flds) > 0


def test_get_fld_names():
    fld_nms = aflds.get_fld_names()
    assert isinstance(fld_nms, list)
    assert len(fld_nms) > 0


def test_get_disp_name():
    assert aflds.get_disp_name(aflds.ADD) == aflds.ADD
