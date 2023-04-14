

import hmda.state_query_form as sqf


def test_get_form():
    assert isinstance(sqf.get_form(), list)


def test_get_form_descr():
    assert isinstance(sqf.get_form_descr(), dict)
