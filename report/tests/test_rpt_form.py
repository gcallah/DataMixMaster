
"""
Test file for rpt_form.py
"""

import report.rpt_form as rfrm


def test_get_form():
    assert isinstance(rfrm.get_form(), list)


def test_get_form_descr():
    assert isinstance(rfrm.get_form_descr(), dict)
