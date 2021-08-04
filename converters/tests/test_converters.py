"""
Test our dataset conversion code.
"""

import converters.converters as conv
import source.data_set as ds


def test_json():
    """
    Our JSON return should be a dictionary:
    """
    assert isinstance(conv.convert(ds.TEST_DS1, conv.JSON), dict)


def test_csv():
    """
    Our CSV return should be a string:
    """
    assert isinstance(conv.convert(ds.TEST_DS1, conv.CSV), str)
