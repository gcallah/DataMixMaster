"""
Test our dataset conversion code.
"""

import converters.convert as conv
import dataset.data_set as ds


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


def test_sorted_json():
    """
    Our JSON return should be a dictionary:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.SORTED_JSON),
        dict
    )


def test_sorted_json_nan_ds():
    """
    We should return NaNs as Nones in any of our JSON responses.
    """
    outp = conv.convert(
        ds.get_test_dset(ds.TEST_DS_NAN), conv.SORTED_JSON
    )
    assert NONE_STR in str(outp[ds.DATA])


def test_csv():
    """
    Our CSV return should be a string:
    """
    assert isinstance(
        conv.convert(ds.get_test_dset(ds.TEST_DS1), conv.CSV),
        str
    )
