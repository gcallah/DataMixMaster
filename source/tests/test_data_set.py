"""
This file contains the tests for the DataSet class.
"""
from unittest.mock import Mock

from source.data_set import DataSet, NAME, ColGetter, VALUE, KEY, TIME_SERIES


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


def test_get_cols_from_keys():
    """
    Sometimes API responses have their data given as a list of dictionaries.
    The keys of these dictionaries are the column names. Here, we test
    that we can collect these column names.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "data"],
        col_hdr_kind=KEY,
        data_path=["irrelevant", "path"],
        data_kind=VALUE,
    )

    mock_resp_json = {
        "to": [
            {
                "data":
                [
                    {
                        "these": "data",
                        "are": "data",
                        "the": "data",
                        "col": "data",
                        "names": "data"
                    }
                ]
            }
        ]
    }

    resp = Mock(
        json=lambda: mock_resp_json
    )

    col_nms = ColGetter.get_col_names(api, resp)
    assert {'these', 'are', 'the', 'col', 'names'} == set(col_nms)
