"""
This file contains the tests for the DataSet class.
"""
from unittest.mock import Mock

import pytest

from source.data_set import DataSet, NAME, ColGetter, VALUE, KEY, \
    TIME_SERIES, FIRST_DATA_ELEMENT, SUBSEQUENT_DATA_ELEMENTS, SEPARATE_LIST, \
    ResponseHelper
from source.exceptions import APIConfigurationException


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
    api_id = 123456789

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

    col_nms = ColGetter(
        api_id=api_id,
        api=api,
        resp_json=mock_resp_json
    ).get_col_names()

    assert ['these', 'are', 'the', 'col', 'names'] == col_nms


def test_get_cols_from_first_data_element():
    """
    Sometimes API responses have their data given as a list of lists,
    and the first list contains the column names. This tests that we
    can retrieve those.

    Note: In this case, it is important we retain the order the column
    names are given to us. If two column names swapped places, then
    the data would be incorrectly labeled.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "data"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["irrelevant", "path"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "data": [
                    [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                    ],
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    col_nms = ColGetter(
        api_id=api_id,
        api=api,
        resp_json=mock_resp_json
    ).get_col_names()

    assert ['these', 'are', 'the', 'col', 'names'] == col_nms


def test_get_cols_from_separate_list():
    """
    Sometimes API responses have their column names given in a list
    separate from the data. We test that we can get those column names
    here.

    Note: In this case, it is important we retain the order the column
    names are given to us. If two column names swapped places, then
    the data would be incorrectly labeled.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        col_hdr_kind=SEPARATE_LIST,
        data_path=["to", 1, "data"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "columns": [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                ]
            },
            {
                "data": [
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    col_nms = ColGetter(
        api_id=api_id,
        api=api,
        resp_json=mock_resp_json
    ).get_col_names()

    assert ['these', 'are', 'the', 'col', 'names'] == col_nms


def test_no_col_hdr_path():
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        # missing col_hdr_path
        col_hdr_kind=SEPARATE_LIST,
        data_path=["to", 1, "data"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "columns": [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                ]
            },
            {
                "data": [
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    with pytest.raises(APIConfigurationException):
        ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_no_col_hdr_kind():
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        # missing col_hdr_kind
        data_path=["to", 1, "data"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "columns": [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                ]
            },
            {
                "data": [
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    with pytest.raises(APIConfigurationException):
        ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_bad_col_hdr_path():
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["bad", "path"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["to", 1, "data"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "columns": [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                ]
            },
            {
                "data": [
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    with pytest.raises(APIConfigurationException):
        ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_bad_data_path():
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=TIME_SERIES,
        stype="1M",
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["bad", "path"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )

    mock_resp_json = {
        "to": [
            {
                "columns": [
                        "these",
                        "are",
                        "the",
                        "col",
                        "names"
                ]
            },
            {
                "data": [
                    [
                        "data point 1",
                        0,
                        1,
                        2,
                        3
                    ],
                    [
                        "data point 2",
                        0,
                        1,
                        2,
                        3
                    ]
                ]
            }
        ]
    }

    mock_resp = Mock(
        json=lambda: mock_resp_json
    )

    with pytest.raises(APIConfigurationException):
        ResponseHelper(
            api_id=api_id,
            api=api,
            resp=mock_resp
        ).extract_df()
