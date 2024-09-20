import pytest

import backendcore.data.form_filler as ff

import geo_data.state_form as sform

def test_get_form():
    ret = sform.get_form()
    assert isinstance(ret, list)
    assert ret == sform.get_form()

def test_get_form_fake_code():
    ret = sform.get_form()
    assert ret

def test_get_form_descr():
    assert isinstance(sform.get_form_descr(), dict)


def test_get_fld_names():
    assert isinstance(sform.get_fld_names(), list)
