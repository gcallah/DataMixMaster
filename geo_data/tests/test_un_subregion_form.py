import geo_data.un_subregion_form as unsregform


def test_get_form():
    assert isinstance(unsregform.get_form(), list)


def test_get_form_descr():
    assert isinstance(unsregform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(unsregform.get_fld_names(), list)
