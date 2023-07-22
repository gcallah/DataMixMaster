import geo_data.division_form as dform


def test_get_form():
    assert isinstance(dform.get_form(), list)


def test_get_form_descr():
    assert isinstance(dform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(dform.get_fld_names(), list)
