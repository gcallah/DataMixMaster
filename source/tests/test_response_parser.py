from unittest.mock import Mock

import pytest

from source.constants import TIME_SERIES, KEY, VALUE, FIRST_DATA_ELEMENT, \
    SUBSEQUENT_DATA_ELEMENTS, SEPARATE_LIST
from source.exceptions import APIConfigurationException
from source.response_parser import _ColGetter, ResponseParser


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

    col_nms = _ColGetter(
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

    col_nms = _ColGetter(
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

    col_nms = _ColGetter(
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
        _ColGetter(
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
        _ColGetter(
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
        _ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_no_data_path():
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
        # missing data path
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
        ResponseParser(
            api_id=api_id,
            api=api,
            resp=mock_resp
        ).extract_df()


def test_no_data_kind():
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
        data_path=["to", 0, "data"]
        # missing data kind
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
        ResponseParser(
            api_id=api_id,
            api=api,
            resp=mock_resp
        ).extract_df()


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
        ResponseParser(
            api_id=api_id,
            api=api,
            resp=mock_resp
        ).extract_df()
