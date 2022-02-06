# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Provides the ResponseParser class for parsing API responses
into pandas DataFrames.
"""
from json import JSONDecodeError
from io import StringIO
import typing as t
from typing import Union

import numpy as np
import pandas as pd
from requests.models import Response

from exceptions.exceptions import APIConfigurationError
from common.log import log_error


TEMP_IDX_NM = "temporary index"

# Labels indicating the structure of an API's response JSON.
PARSER = 'lxml'
JSON = 'json'
CSV = 'csv'
HTML = 'html'
FORMAT = 'format'
DEF_FORMAT = JSON

COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'

KEY = 'key'
VALUE = 'value'
SEPARATE_LIST = 'separate list'
FIRST_DATA_ELEMENT = 'first data element'
SUBSEQUENT_DATA_ELEMENTS = 'subsequent data elements'
FIRST_INDEX_KEYED_DICT = 'first index keyed dict'
SUBSEQ_LIST_DICT_KEY = 'subsequent list dict keys'
SUBSEQUENT_LIST_DICT_VALS = 'subsequent list dict values'
INDEX_KEYED = 'index keyed'

ORIENTATION = 'orientation'
HORIZONTAL = 'horizontal'
VERTICAL = 'vertical'
DEF_ORIENTATION = HORIZONTAL

# csv fields
HEADER_LINE_NO = 'header_line_no'


def extract_df(api_id: str,
               api: dict,
               resp: Response) -> t.Optional[pd.DataFrame]:
    """
    Returns API data as pandas DataFrame
    """
    if _unparsable_response(resp):
        return None
    df = _extract_fmt(api_id, api, resp)
    return _orient(df, api)


def _extract_fmt(api_id: str,
                 api: dict,
                 resp: Response) -> pd.DataFrame:
    """
    Extracts a DataFrame from a format.
    """
    fmt = api.get(FORMAT, DEF_FORMAT)
    if fmt == JSON:
        return _extract_from_json(api_id, api, resp)
    elif fmt == CSV:
        return _extract_from_csv(resp, api)
    elif fmt == HTML:
        return _extract_from_html(resp)


def _orient(df: pd.DataFrame, api: dict):
    """
    Orients a DataSet so that it's vertical.
    """
    if api.get(ORIENTATION) == HORIZONTAL:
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
    return df


def _extract_from_csv(resp: Response, api: dict) -> pd.DataFrame:
    if header_line_no := api.get(HEADER_LINE_NO):
        return pd.read_csv(StringIO(resp.text), header=header_line_no)
    return pd.read_csv(StringIO(resp.text))


def _extract_from_html(resp: Response) -> pd.DataFrame:
    return pd.read_html(resp.text)[0]


def _traverse(resp_json, api_id,
              data_path: list) -> Union[dict, list]:
    """
    Returns the dict or list in the json that is as close to the response's
    data as possible.
    """
    resp_data = resp_json
    for p in data_path:
        try:
            resp_data = resp_data[p]
        except KeyError:
            raise APIConfigurationError(
                f"API (id = {api_id}) has invalid col_hdr_path."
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
    elif data_kind == SUBSEQUENT_LIST_DICT_VALS:
        return _extract_df_subsequent_list_dict_values(data_stuff, col_names)
    else:
        raise APIConfigurationError(
            f"Unknown data kind: {data_kind}."
        )
    return df_dict


def _extract_from_json(api_id, api, resp) -> pd.DataFrame:
    """
    Builds a DataFrame from the API response JSON.
    """
    data_path = api.get(DATA_PATH)
    data_kind = api.get(DATA_KIND)
    try:
        resp_json = resp.json()
    except JSONDecodeError:
        log_error(f"JSONDecodeError - raw response: {resp.text}")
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
    col_names = _ColGetter(
        api_id=api_id,
        api=api,
        resp_json=resp_json
    ).get_col_names()
    data_stuff = _traverse(resp_json, api_id, data_path)
    df_dict = _assemble_df_dict(data_kind, data_stuff, col_names)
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


class _ColGetter:
    """
    For parsing column names from a json API response.
    """
    def __init__(self,
                 api_id: str,
                 api: dict,
                 resp_json: Union[dict, list]):
        self.api_id = api_id
        self.col_hdr_path = api.get(COL_HDR_PATH)
        self.col_hdr_kind = api.get(COL_HDR_KIND)
        self.resp_json = resp_json

    def get_col_names(self) -> list:
        """
        Gets the names of the DataSet's columns.
        """
        if self.col_hdr_path is None:
            raise APIConfigurationError(
                f"Could not build DataSet from "
                f" call to API (id = {self.api_id}):"
                f" no col_hrd_path specified."
            )
        if self.col_hdr_kind is None:
            raise APIConfigurationError(
                f"Could not build DataSet from "
                f" call to API (id = {self.api_id}):"
                f" no col_hrd_kind specified."
            )
        col_stuff = self._traverse(self.col_hdr_path)
        return self._extract(col_stuff)

    def _traverse(self,
                  path: list) -> Union[dict, list]:
        """
        Returns the dict or list in the json that is as close to the response's
        column names as possible.
        """
        x = self.resp_json
        for p in path:
            try:
                x = x[p]
            except KeyError:
                raise APIConfigurationError(
                    f"API (id = {self.api_id}) has invalid col_hdr_path."
                )
        return x

    def _extract(self,
                 col_stuff: dict or list) -> list:
        """
        Makes a list of column names from the part of the json response
        that has the column information.
        """
        if self.col_hdr_kind not in _COL_HDR_KIND_EXTRACTOR:
            raise APIConfigurationError(
                f"Unknown col_hdr_kind: {self.col_hdr_kind}."
            )
        extractor = _COL_HDR_KIND_EXTRACTOR[self.col_hdr_kind]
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


_COL_HDR_KIND_EXTRACTOR = {
    SEPARATE_LIST: _extract_sep_list_cols,
    KEY: _extract_key_cols,
    FIRST_DATA_ELEMENT: _extract_first_data_element_cols,
    FIRST_INDEX_KEYED_DICT: _extract_index_keyed_dict_cols,
    SUBSEQ_LIST_DICT_KEY: _extract_subseq_list_dict_key
}


CLIENT_ERR_LEAD_DIGIT = 4
SERVER_ERR_LEAD_DIGIT = 5


def _unparsable_response(resp: Response):
    """
    Returns True if we can't make a data set from the response.
    """
    return resp.status_code // 100 in [
        CLIENT_ERR_LEAD_DIGIT, SERVER_ERR_LEAD_DIGIT
    ]
