import pytest

import backendcore.data.form_filler as ff

import geo_data.state_form as sform


def test_get_form():
    ret = sform.get_form()
    assert isinstance(ret, list)


def test_get_form_descr():
    assert isinstance(sform.get_form_descr(), dict)


def test_get_fld_names():
    names = sform.get_fld_names()
    assert isinstance(names, list)
    for name in names:
        assert isinstance(name, str)
