import geo_data.un_countries_form as uncntrform


def test_get_form():
    assert isinstance(uncntrform.get_form(), list)


def test_get_form_descr():
    assert isinstance(uncntrform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(uncntrform.get_fld_names(), list)
