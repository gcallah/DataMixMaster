"""
Test our dataset conversion code.
"""

import report.converters.convert as conv
import report.data_set as ds


NONE_STR = str(None)


def test_json():
    """
    Our JSON return should be a dictionary:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.JSON),
        dict
    )


def test_html():
    """
    Our HTML return should be a str:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.HTML),
        str
    )


def test_ptml():
    """
    Our PTML return should be a str:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.PTML),
        str
    )


def test_csv():
    """
    Our CSV return should be a string:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.CSV),
        str
    )
