# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Provides the ResponseParser class for parsing API responses
into pandas DataFrames.
"""
from io import StringIO
from typing import Union

import numpy as np
import pandas as pd

from common.api_consts import (
    COL_HDR_PATH, COL_HDR_KIND, DATA_PATH, DATA_KIND, HDR_LINE_NO
)

from exceptions.exceptions import APIConfigurationError

import datasource.data_frame as dfr

TEMP_IDX_NM = "temporary index"

# Labels indicating the format of an API's response.
# PARSER = 'lxml'
JSON = 'json'
CSV = 'csv'
HTML = 'html'
FORMAT = 'format'
DEF_FORMAT = JSON

KEY = 'key'
VALUE = 'value'
SEPARATE_LIST = 'separate list'
FIRST_DATA_ELEMENT = 'first data element'
SUBSEQUENT_DATA_ELEMENTS = 'subsequent data elements'
FIRST_INDEX_KEYED_DICT = 'first index keyed dict'
SUBSEQ_LIST_DICT_KEYS = 'subsequent list dict keys'
DICT_DICT_KEYS = 'dict dict keys'
SUBSEQ_LIST_DICT_VALS = 'subsequent list dict values'
DICT_DICT_VALS = 'dict dict values'
INDEX_KEYED = 'index keyed'

ORIENTATION = 'orientation'
HORIZONTAL = 'horizontal'
VERTICAL = 'vertical'
DEF_ORIENTATION = HORIZONTAL
DEF_HDR_LINE = 1


def extract_df(api_id: str, api_info: dict, api_data) -> dfr.DataFrame:
    """
    Returns JSON (or other format) data as our DataFrame.
    """
    fmt = api_info.get(FORMAT, DEF_FORMAT)
    if fmt == JSON:
        pd_df = extract_from_json(api_id, api_info, api_data)
        pd_df = _orient(pd_df, api_info.get(ORIENTATION, VERTICAL))
        dframe = dfr.DataFrame(pd_df=pd_df)
    elif fmt == CSV:
        dframe = extract_from_csv(_get_hdr_line_num(api_info),
                                  api_data)
    elif fmt == HTML:
        dframe = extract_from_html(api_data)
    return dframe


def _get_hdr_line_num(api_info: dict) -> int:
    hdr_line_num = api_info.get(HDR_LINE_NO, DEF_HDR_LINE)
    if hdr_line_num:
        hdr_line_num -= 1  # kludge because code counts from 0
    return hdr_line_num


def _orient(df: pd.DataFrame, orientation: str) -> pd.DataFrame:
    """
    Orients a DataSet so that it's vertical.
    """
    if orientation == HORIZONTAL:
        df = df.T
        # Transposing the index might have made the top
        # row of the original table into the index - which
        # may not be what we want. Rather, we'll let primary
        # key maker determine which column(s) should serve as
        # the index.
        df = df.reset_index()
        # assume that after having transposed the matrix,
        # the first row has the column names
        df = df.rename(columns=df.iloc[0])
        df = df.iloc[1:]
        # reset the index so it starts at 0, since that's what we expect to
        # have right after a response is parsed.
        df.index = np.arange(len(df))
    return df


def extract_from_csv(hdr_line_num, text) -> pd.DataFrame:
    return dfr.DataFrame.from_csv(StringIO(text), header=hdr_line_num)


def extract_from_html(text, table_num=0) -> pd.DataFrame:
    return dfr.DataFrame.from_html(text, table_num)


def find_data(api_id, api_data, data_path: list):
    """
    Returns the dict or list in the json that matches the response's
    data.
    """
    resp_data = api_data
    for p in data_path:
        try:
            resp_data = resp_data[p]
        except KeyError:
            raise APIConfigurationError(
                f"API (id = {api_id}) has invalid data_path."
            )
    return resp_data


def _assemble_df_dict(data_kind,
                      data_stuff: Union[dict, list],
                      col_names: list) -> dict:
    """
    Assembles a dataframe from the part of the json response that has the
    data.
    """
    df_dict = dict()
    if data_kind == VALUE:
        for key in col_names:
            df_dict[key] = [x.get(key) for x in data_stuff]
    elif data_kind == SUBSEQUENT_DATA_ELEMENTS:
        for i, cn in enumerate(col_names):
            df_dict[cn] = [x[i] for x in data_stuff[1:]]
    elif data_kind == INDEX_KEYED:
        return _extract_df_index_keyed(data_stuff, col_names)
    elif data_kind == SEPARATE_LIST:
        for i, cn in enumerate(col_names):
            df_dict[cn] = [x[i] for x in data_stuff]
    elif data_kind == SUBSEQ_LIST_DICT_VALS:
        return _extract_df_subsequent_list_dict_values(data_stuff, col_names)
    elif data_kind == DICT_DICT_VALS:
        return _extract_df_dict_dict_values(data_stuff, col_names)
    else:
        raise APIConfigurationError(
            f"Unknown data kind: {data_kind}."
        )
    return df_dict


def extract_from_json(api_id, api_info, api_data) -> pd.DataFrame:
    """
    Builds a DataFrame from the API response JSON.
    """
    data_path = api_info.get(DATA_PATH)
    data_kind = api_info.get(DATA_KIND)
    if data_path is None:
        raise APIConfigurationError(
            f"Could not build DataSet from "
            f" call to API (id = {api_id}):"
            f" no data_path specified."
        )
    if data_kind is None:
        raise APIConfigurationError(
            f"Could not build DataSet from "
            f" call to API (id = {api_id}):"
            f" no data_kind specified."
        )
    col_names = get_col_names(api_id,
                              api_info.get(COL_HDR_PATH),
                              api_info.get(COL_HDR_KIND),
                              api_data)
    data = find_data(api_id, api_data, data_path)
    df_dict = _assemble_df_dict(data_kind, data, col_names)
    return pd.DataFrame(df_dict)


def _extract_df_index_keyed(data_stuff: dict, col_names: list):
    df_dict = dict()
    df_dict[TEMP_IDX_NM] = list(data_stuff)
    data_stuff_vals = [val for _, val in data_stuff.items()]
    for col_nm in col_names:
        df_dict[col_nm] = [x.get(col_nm) for x in data_stuff_vals]
    return df_dict


def _extract_df_subsequent_list_dict_values(data_stuff: dict, col_names: list):
    df_dict = dict()
    for cn in col_names:
        df_dict[cn] = [x.get(cn) for x in data_stuff[1]]
    return df_dict


def _extract_df_dict_dict_values(data_stuff: dict, col_names: list):
    df_dict = dict()
    for cn in col_names:
        df_dict[cn] = [data_stuff[x].get(cn) for x in data_stuff]
    return df_dict


def get_col_names(api_id,
                  col_hdr_path,
                  col_hdr_kind,
                  api_data) -> list:
    """
    Gets the names of the DataSet's columns.
    """
    if col_hdr_path is None:
        raise APIConfigurationError(
            f"Could not build DataSet from "
            f" call to API (id = {api_id}):"
            f" no col_hrd_path specified."
        )
    if col_hdr_kind is None:
        raise APIConfigurationError(
            f"Could not build DataSet from "
            f" call to API (id = {api_id}):"
            f" no col_hrd_kind specified."
        )
    col_names = find_col_names(api_id,
                               api_data,
                               col_hdr_path)
    return make_col_nm_list(col_hdr_kind, col_names)


def find_col_names(api_id: str, api_data: dict,
                   path: list) -> Union[dict, list]:
    """
    Traverse a (possibly) nested structure to find the column
    names of the data.
    """
    search_loc = api_data
    for next_key in path:
        try:
            search_loc = search_loc[next_key]
        except KeyError:
            raise APIConfigurationError(
                f'({api_id=}) has col_hdr_path problem; {next_key=}'
            )
    return search_loc


def make_col_nm_list(col_hdr_kind, col_stuff: dict or list) -> list:
    """
    Makes a list of column names from the part of the json response
    that has the column information.
    """
    if col_hdr_kind not in _COL_HDR_KIND_EXTRACTOR:
        raise APIConfigurationError(
            f"Unknown col_hdr_kind: {col_hdr_kind}."
        )
    extractor = _COL_HDR_KIND_EXTRACTOR[col_hdr_kind]
    return extractor(col_stuff)


def _extract_key_cols(col_stuff: Union[dict, list]):
    col_names = []
    fst_entry = col_stuff[0]
    for key in fst_entry:
        col_names.append(key)
    return col_names


def _extract_first_data_element_cols(col_stuff: Union[dict, list]):
    col_names = []
    fst_entry = col_stuff[0]
    for key in fst_entry:
        col_names.append(key)
    return col_names


def _extract_sep_list_cols(col_stuff: Union[dict, list]):
    col_names = []
    for element in col_stuff:
        col_names.append(element)
    return col_names


def _extract_index_keyed_dict_cols(col_stuff: Union[dict, list]):
    fst_idx = list(col_stuff)[0]
    fst_entry = col_stuff[fst_idx]
    return [key for key in fst_entry]


def _extract_subseq_list_dict_key(col_stuff: Union[dict, list]):
    """
    Extracts column headers "col_1" and "col_2" from a json list of this form:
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
    assert isinstance(col_stuff, list)
    return [key for key in col_stuff[1][0]]


def _extract_dict_dict_key(col_stuff: Union[dict, list]):
    """
    Extracts column headers "col_1" and "col_2" from a json list of this form:
    {
        "a": {
            "col_1": "val_1",
            "col_2": "val_2"
        },
        "b": {
            "col_1": "val_1",
            "col_2": "val_2"
        }
    }
    """
    assert isinstance(col_stuff, dict)
    return list(list(col_stuff.items())[0][1].keys())


_COL_HDR_KIND_EXTRACTOR = {
    SEPARATE_LIST: _extract_sep_list_cols,
    KEY: _extract_key_cols,
    FIRST_DATA_ELEMENT: _extract_first_data_element_cols,
    FIRST_INDEX_KEYED_DICT: _extract_index_keyed_dict_cols,
    SUBSEQ_LIST_DICT_KEYS: _extract_subseq_list_dict_key,
    DICT_DICT_KEYS: _extract_dict_dict_key,
}

TEST_START_DATE = '2020-01-01'

TEST_COL_NM = 'a'
TEST_COL2_NM = 'b'
TEST_RESP_JSON = {
    "observations": [
        {"date": TEST_START_DATE,
         TEST_COL_NM: 1,
         TEST_COL2_NM: 3,
         },
        {"date": "2020-02-01",
         TEST_COL_NM: 2,
         TEST_COL2_NM: 4,
         }
    ]
}
