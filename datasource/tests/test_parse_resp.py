# Copyright © 2020 API MixMaster LLC. All rights reserved.

import pytest

import data.freq as frq
import datasource.dtype as dtyp
import datasource.data_frame as dfr
import datasource.parse_resp as pr
from datasource.parse_resp import (
    COL_HDR_PATH, extract_df
)

from common.api_consts import (
    DICT, KEY, VAL, ALL, STRUCT, DICT_TYPE, POS_TYPE,
    LIST, POS_SINGLE, ANY, POS,
)

HTTP_OK = 200
CLIENT_ERROR = 400
INTERNAL_SERVER_ERROR = 500

FAKE_API_ID = '123456789'

KEY_1 = "2020-01-01"
KEY_2 = "2020-01-02"
SUB_KEY_1 = "key a"
SUB_KEY_2 = "key b"
SUB_KEY_3 = "key c"
SUB_KEY_4 = "key d"
SUB_VAL_1 = "sub val 1"
SUB_VAL_2 = "sub val 2"
SUB_VAL_3 = "sub val 3"
SUB_VAL_4 = "sub val 4"

VAL_1 = {
    SUB_KEY_1: SUB_VAL_1,
    SUB_KEY_2: SUB_VAL_2,
}


VAL_2 = {
    SUB_KEY_3: SUB_VAL_3,
    SUB_KEY_4: SUB_VAL_4,
}

DICT_JSON = {
    KEY_1: VAL_1,
    KEY_2: VAL_2,
}

LIST_JSON = [VAL_1, VAL_2]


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
        data_path=["irrelevant", "path"],
    )


def test_no_data_path(test_api):
    """
    Test that if the API does not have a data path, we raise an exception.
    """

    with pytest.raises(Exception):
        extract_df(FAKE_API_ID, test_api, DICT_JSON)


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


def test_parse_json_dict_all_keys():
    """
    Test that we are able to extract keys from a dictionary
    {
    "a": 'test',
    "b": 'test2'
    }
    should return
    ["a", "b"]
    with an instruction set of
    [{struct:'dict', type:'key', pos_type:'all'}]
    """
    path = [{STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [KEY_1, KEY_2]
    assert resp == expected_resp


def test_parse_json_dict_all_values():
    """
    Test that we are able to extract values from a dictionary
    {
    "a": 'test',
    "b": 'test2'
    }
    should return
    ["test", "test2"]
    with an instruction set of
    [{struct:'dict', type:'value', pos_type:'all'}]
    """
    path = [{STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [VAL_1, VAL_2]
    assert resp == expected_resp


def test_parse_json_dict_all_sub_keys():
    """
    Test that we are able to extract sub keys from a dictionary
    {
    "a": {
        "k1": "v1",
        "k2": "v2",
    },
    "b": {
        "k3": "v3",
        "k4": "v4",
    }
    }
    should return
    [["k1", "k2"], ["k3", "k4"]]
    with an instruction set of
    [{struct:'dict', type:'value', pos_type:'all'},
    {struct:'dict', type:'key', pos_type:'all'}]]
    """
    path = [{STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL},
            {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [[SUB_KEY_1, SUB_KEY_2], [SUB_KEY_3, SUB_KEY_4]]
    assert resp == expected_resp


def test_parse_json_dict_all_sub_values():
    """
    Test that we are able to extract sub keys from a dictionary
    {
    "a": {
        "k1": "v1",
        "k2": "v2",
    },
    "b": {
        "k3": "v3",
        "k4": "v4",
    }
    }
    should return
    [["v1", "v2"], ["v3", "v4"]]
    with an instruction set of
    [{struct:'dict', type:'value', pos_type:'all'},
    {struct:'dict', type:'value', pos_type:'all'}]]
    """
    path = [{STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL},
            {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [[SUB_VAL_1, SUB_VAL_2], [SUB_VAL_3, SUB_VAL_4]]
    assert resp == expected_resp


def test_parse_list_all_values():
    """
    Test that we are able to extract all values from a list
    ["a", "b"]
    should retur
    ["a", "b"]
    with an instruction set of:
    [{struct:'list', pos_type:'all'}]
    This seems useless but it is a part of a recursive function
    """
    path = [{STRUCT: LIST, POS_TYPE: ALL}]
    resp = pr.parse_json(FAKE_API_ID, path, LIST_JSON)
    expected_resp = [VAL_1, VAL_2]
    assert resp == expected_resp


def test_parse_list_any_values():
    """
    Test that we are able to extract all values from a list
    ["a", "b"]
    should return
    ["a"]
    with an instruction set of:
    [{struct:'list', pos_type:'any'}]
    """
    path = [{STRUCT: LIST, POS_TYPE: ANY}]
    resp = pr.parse_json(FAKE_API_ID, path, LIST_JSON)
    expected_resp = [VAL_1]
    assert resp == expected_resp


def test_parse_list_single_value():
    """
    Test that we are able to extract all values from a list
    ["a", "b"]
    should return
    ["b"]
    with an instruction set of:
    [{struct:'list', pos_type:'single', pos:1}]
    """
    path = [{STRUCT: LIST, POS_TYPE: POS_SINGLE, POS: 1}]
    resp = pr.parse_json(FAKE_API_ID, path, LIST_JSON)
    expected_resp = [VAL_2]
    assert resp == expected_resp


def test_parse_json_dict_any_value():
    """
    Test that we are able to extract values from a dictionary
    {
    "a": 'test',
    "b": 'test2'
    }
    should return
    ["test"]
    with an instruction set of:
    [{struct:'dict', type:'value', pos_type:'any'}]
    """
    path = [{STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ANY}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [VAL_1]
    assert resp == expected_resp


def test_parse_json_dict_single_value():
    """
    Test that we are able to extract values from a dictionary
    {
    "a": 'test',
    "b": 'test2'
    }
    should return
    ["test2"]
    with an instruction set of:
    [{struct:'dict', type:'value', pos_type:'single', pos:"b"}]
    """
    path = [{STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: POS_SINGLE, POS: KEY_2}]
    resp = pr.parse_json(FAKE_API_ID, path, DICT_JSON)
    expected_resp = [VAL_2]
    assert resp == expected_resp
