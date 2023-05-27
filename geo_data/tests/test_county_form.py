import geo_data.county_form as cform


def test_get_form():
    assert isinstance(cform.get_form(), list)


def test_get_form_descr():
    assert isinstance(cform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(cform.get_fld_names(), list)
