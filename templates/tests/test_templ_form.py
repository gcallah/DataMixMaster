import templates.templ_form as tform


def test_get_form():
    assert isinstance(tform.get_form(), list)


def test_get_form_descr():
    assert isinstance(tform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(tform.get_fld_names(), list)
