"""
Test suite for html_conv.py
"""

import common.html_out as hout
import datasource.data_frame as dfr
import datasource.stype as styp
import report.data_set as ds
import report.converters.html_conv as hconv


def test_build_thead():
    assert hout.TH in hconv.build_thead(ds.get_test_dset(ds.TEST_DS1), None)


def test_build_tbody():
    # something funky about ds.TEST_DS1 so that its index is a string!
    tbody = hconv.build_tbody(ds.get_test_dset(ds.TEST_DS1))
    assert hout.TR in tbody


def test_create_style():
    assert hout.STYLE in hconv.create_style()


def test_build_head():
    assert hout.HEAD in hconv.build_head(None, None)


def test_build_table():
    pass
    # assert hout.TABLE in hconv.build_table(ds.TEST_DS1)


def test_nan_caps():
    """
    Test that NaN values are presented in the table as "NaN".
    """
    nan_dset = ds.make_test_dset(
        col_nms=['a'],
        data=[None, None],
        dindex=dfr.DateIndex(start='2020-01-01', periods=2, freq=styp.MONTHLY),
        stype=styp.MONTHLY,
    )
    assert "NaN" in hconv.build_table(nan_dset)
