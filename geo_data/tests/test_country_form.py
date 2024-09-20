import pytest

import backendcore.data.form_filler as ff

import geo_data.country_form as cform

def test_get_form():
    ret = cform.get_form()
    assert isinstance(ret, list)


def test_get_form_descr():
    ret = cform.get_form_descr()
    assert isinstance(ret, dict)


def test_get_fld_names():
     ret = cform.get_fld_names()
     assert isinstance(ret, list)
