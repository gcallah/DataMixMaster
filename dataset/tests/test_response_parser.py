# Copyright © 2020 API MixMaster LLC. All rights reserved.

from unittest.mock import Mock

import pytest
import pandas as pd

from exceptions.exceptions import APIConfigurationError
import datasource.stype as styp
import dataset.constants as dsc
import dataset.response_parser as rp
from dataset.response_parser import (
    _ColGetter, KEY, VALUE,
    SEPARATE_LIST, FIRST_DATA_ELEMENT, SUBSEQUENT_DATA_ELEMENTS, extract_df,
    HORIZONTAL
)

HTTP_OK = 200
CLIENT_ERROR = 400
INTERNAL_SERVER_ERROR = 500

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


def _get_test_api() -> dict:
    return dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=rp.FIRST_INDEX_KEYED_DICT,
        data_path=["irrelevant", "path"],
        data_kind=rp.INDEX_KEYED,
    )


def test_get_cols_from_first_index_keyed_dict():
    """
    Test that we can get columns from the response's first
    index keyed dict.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=rp.FIRST_INDEX_KEYED_DICT,
        data_path=["irrelevant", "path"],
        data_kind=rp.INDEX_KEYED,
    )

    mock_resp_json = INDEX_KEYED_JSON

    col_nms = _ColGetter(
        api_id=api_id,
        api=api,
        resp_json=mock_resp_json
    ).get_col_names()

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
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=rp.SUBSEQ_LIST_DICT_KEY,
        data_path=["irrelevant", "path"],
        data_kind=rp.INDEX_KEYED,
    )

    mock_resp_json = LIST_2ND_DICT

    col_nms = _ColGetter(
        api_id=api_id,
        api=api,
        resp_json=mock_resp_json
    ).get_col_names()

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
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
    api_id = "123456789"

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
    """
    We require that a path to the column names be given. If we don't have one,
    we raise an exception.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    with pytest.raises(APIConfigurationError):
        _ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_no_col_hdr_kind():
    """
    We require the structure of the column names in the response json be
    specified. We test that we raise an exception if one is not given.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    with pytest.raises(APIConfigurationError):
        _ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_bad_col_hdr_path():
    """
    Test that we raise an exception if the given column header path isn't in
    an API's json response.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    with pytest.raises(APIConfigurationError):
        _ColGetter(
            api_id=api_id,
            api=api,
            resp_json=mock_resp_json
        ).get_col_names()


def test_get_data_from_index_keyed():
    """
    Test that we can extract a dataframe from an index-keyed response.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=rp.FIRST_INDEX_KEYED_DICT,
        data_path=[],
        data_kind=rp.INDEX_KEYED,
    )

    mock_resp = Mock(
        status_code=HTTP_OK,
        json=lambda: INDEX_KEYED_JSON
    )

    expected_df = pd.DataFrame(data=[["2020-01-01", 1, 2],
                                     ["2020-01-02", 0, 3]],
                               columns=[rp.TEMP_IDX_NM, "col a", "col b"])

    actual_df = extract_df(
        api_id=api_id,
        api=api,
        resp=mock_resp
    )

    assert actual_df.equals(expected_df)


def test_get_data_from_values():
    """
    Sometimes API responses have their data given as a list of dictionaries.
    The values of these dictionaries contain the data. Here, we test
    that we can assemble a Dataframe for this case.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    mock_resp = Mock(
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    expected_df = pd.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                     ["data point 2", 0, 1, 2, 3]],
                               columns=["these", "are", "the", "col", "names"])

    actual_df = extract_df(
        api_id=api_id,
        api=api,
        resp=mock_resp
    )

    assert actual_df.equals(expected_df)


def test_get_data_from_subsequent_elements():
    """
    Sometimes API responses have their data given as a list of lists.
    The first list contains the column names, and the subsequent lists
    contain the data points. This tests that we can assemble a DataFrame
    from this kind of response.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    mock_resp = Mock(
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    expected_df = pd.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                     ["data point 2", 0, 1, 2, 3]],
                               columns=["these", "are", "the", "col", "names"])

    actual_df = extract_df(
        api_id=api_id,
        api=api,
        resp=mock_resp
    )

    assert actual_df.equals(expected_df)


def test_get_data_from_separate_list():
    """
    Sometimes API responses have their data points given in a list
    separate from the column names. We test that we can assemble a DataFrame
    from such a response.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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

    mock_resp = Mock(
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    expected_df = pd.DataFrame(data=[["data point 1", 0, 1, 2, 3],
                                     ["data point 2", 0, 1, 2, 3]],
                               columns=["these", "are", "the", "col", "names"])

    actual_df = extract_df(
        api_id=api_id,
        api=api,
        resp=mock_resp
    )

    assert actual_df.equals(expected_df)


def test_no_data_path():
    """
    Test that if the API does not have a data path, we raise an exception.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    with pytest.raises(APIConfigurationError):
        extract_df(
            api_id=api_id,
            api=api,
            resp=mock_resp
        )


def test_no_data_kind():
    """
    Test that if the API does not tell us the structure of the
    data in the response, we raise an exception.
    """
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    with pytest.raises(APIConfigurationError):
        extract_df(
            api_id=api_id,
            api=api,
            resp=mock_resp
        )


def test_bad_data_path():
    """
    Test that we raise an exception if we're not given a bad path to the data.
    """
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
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
        status_code=HTTP_OK,
        json=lambda: mock_resp_json
    )

    with pytest.raises(APIConfigurationError):
        extract_df(
            api_id=api_id,
            api=api,
            resp=mock_resp
        )


def test_csv():
    csv_str = '''col_1,col_2
    1,2
    3,4
    '''
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        format='csv',
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["bad", "path"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )
    mock_resp = Mock(
        status_code=HTTP_OK,
        text=csv_str
    )

    df = extract_df(api_id, api, mock_resp)

    expected_df = pd.DataFrame(data=[[1, 2],
                                     [3, 4]],
                               columns=['col_1', 'col_2'])

    assert df.equals(expected_df)


def test_csv_header_line_no():
    """
    Test that we can read the csv table when the header line isn't the first
    one.
    """
    csv_str = '''
some lines that
describe the data
but aren't relevant to it
col_1,col_2
1,2
3,4
    '''
    api_id = 123456789

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        format='csv',
        header_line_no=3,
        url="https://test.col.get.url.com",
        col_hdr_path=["to", 0, "columns"],
        col_hdr_kind=FIRST_DATA_ELEMENT,
        data_path=["bad", "path"],
        data_kind=SUBSEQUENT_DATA_ELEMENTS,
    )
    mock_resp = Mock(
        status_code=HTTP_OK,
        text=csv_str
    )

    df = extract_df(api_id, api, mock_resp)

    expected_df = pd.DataFrame(data=[[1, 2],
                                     [3, 4]],
                               columns=['col_1', 'col_2'])

    assert df.equals(expected_df)


def test_html():
    html_str = '''
    <html>
    <body>
        <table>
            <thead>
                <tr>
                    <th>Date</th>
                    <th>2021</th>
                    <th>2020</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>2/21/2021  </td>
                    <td>1</td>
                    <td>2</td>
                </tr>
                <tr>
                    <td>  2/20/2021  </td>
                    <td> 3 </td>
                    <td>4 </td>
                </tr>
            </tbody>
        </table>
    </body>
    </html>
    '''
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.MONTHLY,
        format='html',
        url="https://test.col.get.url.com",
    )
    mock_resp = Mock(
        status_code=HTTP_OK,
        text=html_str
    )

    df = extract_df(api_id, api, mock_resp)

    expected_df = pd.DataFrame(data=[['2/21/2021', 1, 2],
                                     ['2/20/2021', 3, 4]],
                               columns=['Date', '2021', '2020'])

    assert df.equals(expected_df)


def test_horizontal_html():
    """
    Test that we can read an html table like this:

    Country     2019    2020    2021
    US             1       2       3
    Canada         4       5       6
    """
    html_str = '''
    <html>
    <body>
        <table>
            <thead>
                <tr>
                    <th>Country</th>
                    <th>2019</th>
                    <th>2020</th>
                    <th>2021</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>US</td>
                    <td>1</td>
                    <td>2</td>
                    <td>3</td>
                </tr>
                <tr>
                    <td>Canada</td>
                    <td>4</td>
                    <td>5</td>
                    <td>6</td>
                </tr>
            </tbody>
        </table>
    </body>
    </html>
    '''
    api_id = '123456789'
    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.ANNUALLY,
        format='html',
        orientation=HORIZONTAL,
        url="https://test.col.get.url.com",
    )
    mock_resp = Mock(
        status_code=HTTP_OK,
        text=html_str
    )
    df = extract_df(api_id, api, mock_resp)
    # todo: Consider how the top left corner becomes the column name.
    #   Is there a better way?
    expected_df = pd.DataFrame(
        data=[['2019', 1, 4],
              ['2020', 2, 5],
              ['2021', 3, 6]],
        columns=['Country', 'US', 'Canada'],
        dtype='object'
    )
    assert df.equals(expected_df)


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
    api_id = '123456789'

    api = dict(
        active=True,
        name="a fake api",
        descr="i help you test",
        dtype=dsc.TIME_SERIES,
        stype=styp.DAILY,
        url="https://test.col.get.url.com",
        col_hdr_path=[],
        col_hdr_kind=rp.SUBSEQ_LIST_DICT_KEY,
        data_path=[],
        data_kind=rp.SUBSEQUENT_LIST_DICT_VALS,
    )

    mock_resp = Mock(
        status_code=HTTP_OK,
        json=lambda: LIST_2ND_DICT
    )
    df = extract_df(
        api_id,
        api,
        mock_resp
    )

    expected_df = pd.DataFrame(data=[["2020-01-01", 1, 2],
                                     ["2020-01-02", 3, 4]],
                               columns=["date", "col a", "col b"])

    assert df.equals(expected_df)


def test_parse_client_error():
    """
    Test that we return None when trying to parse a DataSet
    with a 400 status code.
    """
    mock_resp = Mock(
        status_code=CLIENT_ERROR,
         # consider making a resp json matching
         # the default test api.
        json=lambda: LIST_2ND_DICT,
    )
    assert extract_df(
        '123456789',
        _get_test_api(),
        mock_resp,
    ) is None


def test_parse_server_error():
    """
    Test that we return None when trying to parse a DataSet
    with a 500 status code.
    """
    mock_resp = Mock(
        status_code=INTERNAL_SERVER_ERROR,
        # consider making a resp json matching
        # the default test api.
        json=lambda: LIST_2ND_DICT,
    )
    assert extract_df(
        '123456789',
        _get_test_api(),
        mock_resp,
    ) is None
