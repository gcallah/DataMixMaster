"""
This file contains the tests for the DataSet class.
"""

from source.data_set import DataSet
from source.constants import NAME


def test_to_json():
    """
    Testing whether to_json() really creates a dictionary.
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert type(ds.to_json()) is dict


def test_repr():
    """
    Make sure `__repr__()` returns a dictionary with NAME as a key.
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert NAME in repr(ds)


def test_len_no_data():
    """
    Testing whether dataset's len method return number of rows
    """
    ds = DataSet(name="hello world", descr="I'm here for my test.")
    assert len(ds) == 0
