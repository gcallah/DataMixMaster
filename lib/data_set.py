# Copyright © 2020-2021 API MixMaster LLC. All rights reserved.
"""
Defines the DataSet class.
"""
import json
from typing import List, Union, Optional

import pandas as pd

from lib.time_fmt import TYPE_TO_DATE_FORMAT
from source.response_parser import extract_df, ORIENTATION, DEF_ORIENTATION

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# DataSet fields
NAME = 'name'
DESCR = 'descr'
TAG = 'tag'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
COL_TYPE = 'type'

# Col fields
FOOTNOTES = 'footnotes'
SOURCE = 'source'
LINK = 'link'
DATA_DESCR = 'Data Description'
DEF_DATA_DESCR = 'unmodified'

# sort orders
ASC = 'asc'
DESC = 'desc'

ORDER = 'order'
DEF_JSON_ORIENT = 'index'
DEF_DS_NAME = 'Data Set'
DEF_DS_DESCR = 'Default Data Set'
DEF_ORDER = ASC


class Col(object):
    """
    Contains metadata about a DataSet's column.

    Attributes
    ----------
    name: str
        The column's name.
    type_: str
        The column's datatype.
    footnotes: dict
    """

    def __init__(self,
                 name: str,
                 type_: str = None,
                 footnotes: dict = None):
        self.name = name
        self.type_ = type_
        self.footnotes = footnotes if footnotes else dict()

    def __str__(self):
        return self.name

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def __eq__(self, other):
        return all([self.name == other.name,
                    self.type_ == other.type_,
                    self.footnotes == other.footnotes])

    def __hash__(self):
        return hash(
            (self.name,
             self.type_ or "",
             str(self.footnotes) or "")
        )

    def to_json(self) -> dict:
        return {NAME: self.name,
                COL_TYPE: self.type_,
                FOOTNOTES: self.footnotes}

    @classmethod
    def from_json(cls, json_dict):
        return cls(name=json_dict.get(NAME),
                   type_=json_dict.get(COL_TYPE),
                   footnotes=json_dict.get(FOOTNOTES))

    def copy(self):
        return Col(
            name=self.name,
            type_=self.type_,
            footnotes=self.footnotes.copy()
        )


class DataSet(object):
    """This class represents a distinct collection of data.

    API responses, user-uploaded data, or merges of two DataSets all
    are parsed and stored as a DataSet.

    Attributes
    ----------
    name : str
        The name of the DataSet.
    descr : str
        A description of the DataSet.
    tag : str
        An identifying tag used to refer to a DataSet in an AQL statement
    cols : List[Col]
        A list of the DataSet's columns and metadata about the columns.
        The column's name is unique per DataSet.
    data : pandas.DataFrame
        A Pandas Dataframe
    dtype : str
        The datatype. Examples - "time series", "geographic", "age".
    stype : str
        The sub-type. Examples - "yearly", "postal code".
    our_hdrs : dict
        The API request headers (if the DataSet was made from an API response).
    api_resp_hdrs : dict
        The API response headers (if the DataSet was made from an API
        response).
    order : str
        The intended sort order.
    """

    def __init__(self,
                 name: str,
                 descr: str,
                 tag: str = None,
                 dtype: str = None,
                 stype: str = None,
                 our_hdrs: dict = None,
                 api_resp_hdrs: dict = None,
                 cols: List[Col] = None,
                 df: Optional[pd.DataFrame] = None,
                 orientation: str = None,
                 order: str = None):
        self.name = name
        self.descr = descr
        self.tag = tag
        self.cols = cols
        self.dtype = dtype
        self.stype = stype
        self.our_hdrs = our_hdrs
        self.api_resp_hdrs = api_resp_hdrs
        self.orientation = orientation or DEF_ORIENTATION
        self.order = order or DEF_ORDER
        self.data = df.sort_index(ascending=(self.order.lower() == ASC)) \
            if (df is not None) else None

    def __len__(self):
        """
        Returns the number of rows in the data.
        """
        if self.data is None:
            return 0
        return len(self.data.index)

    def __str__(self):
        return "\n".join([
            f'name = {self.name}',
            f'descr = {self.descr}',
            f'tag = {self.tag}',
            f'cols = {self.cols}',
            f'data = {self.data}',
            f'orientation = {self.orientation}',
            f'dtype = {self.dtype}',
            f'stype = {self.stype}',
            f'our_hdrs = {self.our_hdrs}',
            f'api_resp_hdrs = {self.api_resp_hdrs}',
            f'order = {self.order}'
        ])

    def __repr__(self):
        return f"<DataSet {json.dumps(self.to_json(), indent=4)}>"

    def get_col(self, nm: str):
        """
        Gets a column by name.
        """
        cols = [col for col in self.cols if col.name == nm]
        if not cols:
            return None
        return cols[0]

    def to_json(self) -> dict:
        """
        Returns
        -------
        dict
            The DataSet as a jsonifiable dict.
        """
        return {
            NAME: self.name,
            DESCR: self.descr,
            TAG: self.tag,
            DTYPE: self.dtype,
            STYPE: self.stype,
            OUR_HDRS: self.our_hdrs,
            API_RESP_HDRS: self.api_resp_hdrs,
            COLS: self._cols_to_json(),
            DATA: self._data_to_json(),
            ORIENTATION: self.orientation,
            ORDER: self.order
        }

    def _cols_to_json(self) -> List[dict]:
        """
        Represent our Cols as a jsonifiable list.
        """
        if not self.cols:
            return []
        return [col.to_json() for col in self.cols]

    def _data_to_json(self) -> dict or None:
        """
        Represent our data as a jsonifiable dict.
        """
        if self.data is None:
            return None
        df = self.data.copy(deep=True)
        if self.dtype == TIME_SERIES:
            date_format = TYPE_TO_DATE_FORMAT[self.stype[1:]]
            df.index = df.index.strftime(date_format)
        json_str = df.to_json(orient=DEF_JSON_ORIENT)
        return json.loads(json_str)

    def to_csv(self) -> str:
        """
        Returns
        -------
        str
            Returns our DataSet's data as a csv-formatted string.
        """
        if self.dtype == TIME_SERIES:
            date_format = TYPE_TO_DATE_FORMAT[self.stype[1:])]
            self.data.index = self.data.index.strftime(date_format)
        return self.data.to_csv()

    def copy(self):
        return DataSet(
            name=self.name,
            descr=self.descr,
            tag=self.tag,
            dtype=self.dtype,
            stype=self.stype,
            our_hdrs=self.our_hdrs,
            api_resp_hdrs=self.api_resp_hdrs,
            cols=[col.copy() for col in self.cols],
            df=self.data.copy()
        )
