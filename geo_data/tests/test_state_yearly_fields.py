import geo_data.state_yearly_fields as syf


def test_get_flds():
    flds = syf.get_flds()
    assert isinstance(flds, dict)
    assert len(flds) > 0
