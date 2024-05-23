import geo_data.can_prov_form as cpform


def test_get_form():
    assert isinstance(cpform.get_form(), list)


def test_get_form_descr():
    assert isinstance(cpform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(cpform.get_fld_names(), list)
