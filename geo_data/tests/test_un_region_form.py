import geo_data.un_region_form as unregform


def test_get_form():
    assert isinstance(unregform.get_form(), list)


def test_get_form_descr():
    assert isinstance(unregform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(unregform.get_fld_names(), list)
