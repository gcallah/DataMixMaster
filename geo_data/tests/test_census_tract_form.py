import geo_data.census_tract_form as ctform


def test_get_form():
    assert isinstance(ctform.get_form(), list)


def test_get_form_descr():
    assert isinstance(ctform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(ctform.get_fld_names(), list)
