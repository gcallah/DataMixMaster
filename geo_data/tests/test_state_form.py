import geo_data.state_form as sform

def test_get_form():
    assert isinstance(sform.get_fld_names(), list)

def test_get_form_descr():
    assert isinstance(sform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(sform.get_fld_names(), list)
