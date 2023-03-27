# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pytest

import data.freq as frq
import datasource.dtype as dtyp
import datasource.data_frame as dfr
import datasource.parse_resp as pr
from datasource.parse_resp import (
    COL_HDR_PATH, COL_HDR_KIND,
    get_col_names, KEY, VALUE,
    SEPARATE_LIST, FIRST_DATA_ELEMENT, SUBSEQUENT_DATA_ELEMENTS,
    extract_df)

HTTP_OK = 200
CLIENT_ERROR = 400
INTERNAL_SERVER_ERROR = 500

FAKE_API_ID = '123456789'

INDEX_KEYED_JSON = {
    "2020-01-01": {
        "col a": 1,
        "col b": 2,
    },
    "2020-01-02": {
        "col a": 0,
        "col b": 3,
    }
}


LIST_2ND_DICT = [
    {
        "metadata1": "hello",
        "metadata2": "foo"
    },
    [
        {
            "date": "2020-01-01",
            "col a": 1,
            "col b": 2,
        },
        {
            "date": '2020-01-02',
            "col a": 3,
            "col b": 4,
        }
    ]
]


@pytest.fixture(scope='function')
def test_api() -> dict:
    return dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=pr.FIRST_INDEX_KEYED_DICT,
        data_path=["irrelevant", "path"],
        data_kind=pr.INDEX_KEYED,
    )


def test_get_hdr_line_num(test_api):
    """
    Minus one kludge exists because of dumb idea that the first line
    is line 0.
    """
    assert pr._get_hdr_line_num(test_api) == pr.DEF_HDR_LINE - 1


def test_get_cols_from_first_index_keyed_dict():
    """
    Test that we can get columns from the response's first
    index keyed dict.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=pr.FIRST_INDEX_KEYED_DICT,
        data_path=["irrelevant", "path"],
        data_kind=pr.INDEX_KEYED,
    )
    mock_resp_json = INDEX_KEYED_JSON
    col_nms = get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH),
                            api.get(COL_HDR_KIND), mock_resp_json)
    assert 'col a' in col_nms
    assert 'col b' in col_nms
    assert len(col_nms) == 2


def test_extract_list_2nd_dict_keys():
    """
    Test that we can get the column names from this structure.
    [
        {
            "metadata1": "hello",
            "metadata2": "foo"
        },
        [
            {
                "col_1": "val_1",
                "col_2": "val_2"
            }
        ]
    ]
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=pr.SUBSEQ_LIST_DICT_KEYS,
        data_path=["irrelevant", "path"],
        data_kind=pr.INDEX_KEYED,
    )
    mock_resp_json = LIST_2ND_DICT
    col_nms = get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH), api.get(COL_HDR_KIND), mock_resp_json)
    assert 'date' in col_nms
    assert 'col a' in col_nms
    assert 'col b' in col_nms
    assert len(col_nms) == 3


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
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    col_nms = get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH),
                            api.get(COL_HDR_KIND), mock_resp_json)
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
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    col_nms = get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH), api.get(COL_HDR_KIND), mock_resp_json)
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
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    col_nms = get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH),
                            api.get(COL_HDR_KIND), mock_resp_json)
    assert ['these', 'are', 'the', 'col', 'names'] == col_nms


def test_no_col_hdr_path():
    """
    We require that a path to the column names be given. If we don't have one,
    we raise an exception.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH), api.get(COL_HDR_KIND), mock_resp_json)


def test_no_col_hdr_kind():
    """
    We require the structure of the column names in the response json be
    specified. We test that we raise an exception if one is not given.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH), api.get(COL_HDR_KIND), mock_resp_json)


def test_bad_col_hdr_path():
    """
    Test that we raise an exception if the given column header path isn't in
    an API's json response.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        get_col_names(FAKE_API_ID, api.get(COL_HDR_PATH), api.get(COL_HDR_KIND), mock_resp_json)


def test_get_data_from_index_keyed():
    """
    Test that we can extract a dataframe from an index-keyed response.
    Test is heavily implementation dependent: must be re-written!
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=pr.FIRST_INDEX_KEYED_DICT,
        data_path=[],
        data_kind=pr.INDEX_KEYED,
    )
    expected_df = dfr.DataFrame(data=[["2020-01-01", 1, 2], ["2020-01-02", 0,
                                                             3]],
                                cols=[pr.TEMP_IDX_NM, "col a", "col b"])
    actual_df = extract_df(FAKE_API_ID, api, INDEX_KEYED_JSON)
    assert actual_df == expected_df


def test_get_data_from_values():
    """
    Sometimes API responses have their data given as a list of dictionaries.
    The values of these dictionaries contain the data. Here, we test
    that we can assemble a Dataframe for this case.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "data"],
        col_hdr_kind=KEY,
        data_path=["to", 0, "data"],
        data_kind=VALUE,
    )

    mock_resp_json = {
        "to": [
            {
                "data":
                [
                    {
                        "these": "data point 1",
                        "are": 0,
                        "the": 1,
                        "col": 2,
                        "names": 3
                    },
                    {
                        "these": "data point 2",
                        "are": 0,
                        "the": 1,
                        "col": 2,
                        "names": 3
                    }
                ]
            }
        ]
    }
    expected_df = dfr.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                      ["data point 2", 0, 1, 2, 3]],
                                cols=["these", "are", "the", "col",
                                         "names"])
    actual_df = extract_df(FAKE_API_ID, api, mock_resp_json)
    assert actual_df == expected_df


def test_get_data_from_subsequent_elements():
    """
    Sometimes API responses have their data given as a list of lists.
    The first list contains the column names, and the subsequent lists
    contain the data points. This tests that we can assemble a DataFrame
    from this kind of response.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "data"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["to", 0, "data"],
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
    expected_df = dfr.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                      ["data point 2", 0, 1, 2, 3]],
                                cols=["these", "are", "the", "col",
                                         "names"])
    actual_df = extract_df(FAKE_API_ID, api, mock_resp_json)
    assert actual_df == expected_df


def test_get_data_from_separate_list():
    """
    Sometimes API responses have their data points given in a list
    separate from the column names. We test that we can assemble a DataFrame
    from such a response.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        col_hdr_kind=SEPARATE_LIST,
        data_path=["to", 1, "data"],
        data_kind=SEPARATE_LIST,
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
    expected_df = dfr.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                      ["data point 2", 0, 1, 2, 3]],
                                cols=["these", "are", "the", "col", "names"])
    actual_df = extract_df(FAKE_API_ID, api, mock_resp_json)
    assert actual_df == expected_df


def test_no_data_path():
    """
    Test that if the API does not have a data path, we raise an exception.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        extract_df(FAKE_API_ID, api, mock_resp_json)


def test_no_data_kind():
    """
    Test that if the API does not tell us the structure of the
    data in the response, we raise an exception.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        extract_df(FAKE_API_ID, api, mock_resp_json)


def test_bad_data_path():
    """
    Test that we raise an exception if we're not given a bad path to the data.
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.MONTHLY,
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
    with pytest.raises(Exception):
        extract_df(api_id, api, mock_resp_json)


def test_csv():
    """
    This test was rubbish: must rewrite.
    """
    assert True


def test_csv_header_line_no():
    """
    This test was rubbish: must rewrite.
    """
    assert True


def test_html():
    """
    This test was rubbish: must rewrite.
    """
    assert True


def test_horizontal_html():
    """
    This test was rubbish: must rewrite.
    """
    assert True


def test_extract_list_2nd_dict_vals():
    """
    Test that we can get data from this structure.
    [
        {
            "metadata1": "hello",
            "metadata2": "foo"
        },
        [
            {
                "col_1": "val_1",
                "col_2": "val_2"
            }
        ]
    ]
    """
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dtyp.TIME_SERIES,
        stype=frq.DAILY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=pr.SUBSEQ_LIST_DICT_KEYS,
        data_path=[],
        data_kind=pr.SUBSEQ_LIST_DICT_VALS,
    )
    df = extract_df(
        FAKE_API_ID,
        api,
        LIST_2ND_DICT
    )
    expected_df = dfr.DataFrame(data=[["2020-01-01", 1, 2],
                                      ["2020-01-02", 3, 4]],
                                cols=["date", "col a", "col b"])

    assert df == expected_df
