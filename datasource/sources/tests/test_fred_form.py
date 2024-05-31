import datasource.sources.fred_form as fform


def test_get_form_flds():
    assert isinstance(fform.get_form_flds(), list)
