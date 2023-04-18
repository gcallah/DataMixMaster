

import hmda.fields as flds
import hmda.aggr_query_form as aqf


def test_get_form():
    assert isinstance(aqf.get_form(), list)


def test_get_form_descr():
    assert isinstance(aqf.get_form_descr(), dict)
