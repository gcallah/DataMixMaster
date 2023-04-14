
"""
Test file for rpt_params.py
"""

import report.rpt_params as rparam


def test_get_rpt_params():
    assert isinstance(rparam.get_rpt_params(), list)


def test_get_form_descr():
    assert isinstance(rparam.get_form_descr(), dict)
