
"""
Test suite for html_conv.py
"""

import common.html_out as hout
import source.data_set as ds
import converters.html_conv as hconv


def test_build_thead():
    thead = hconv.build_thead(ds.TEST_DS1, None)
    assert hout.TH in thead


