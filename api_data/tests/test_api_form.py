import api_data.api_form as afrm


def test_get_form():
    form = afrm.get_form()
    assert isinstance(form, list)
    assert len(form) > 0  # form must have at least some element


def test_get_fld_names():
    names = afrm.get_fld_names()
    assert isinstance(names, list)
    for name in names:
        # any field name must be a string!
        assert isinstance(name, str)
