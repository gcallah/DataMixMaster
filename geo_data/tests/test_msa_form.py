import geo_data.msa_form as mform


def test_get_form():
    assert isinstance(mform.get_form(), list)


def test_get_form_descr():
    assert isinstance(mform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(mform.get_fld_names(), list)
