import pytest

import geo_data.ami_form as aform


def test_get_form():
    assert isinstance(aform.get_form(), list)


def test_get_fld_names():
    assert isinstance(aform.get_fld_names(), list)


def test_get_query_fld_names():
    assert isinstance(aform.get_query_fld_names(), list)
