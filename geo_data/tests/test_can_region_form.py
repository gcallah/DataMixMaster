import geo_data.region_form as rform


def test_get_form():
    assert isinstance(rform.get_form(), list)


def test_get_form_descr():
    assert isinstance(rform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(rform.get_fld_names(), list)
