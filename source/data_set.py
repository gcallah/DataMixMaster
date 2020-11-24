# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Defines the DataSet class.
"""
import json
from typing import List

import pandas as pd

from source.api import call, URL
from source.common import TIME_SERIES, DAILY, MONTHLY, YEARLY
from source.response_parser import ResponseParser
from source.key_maker import PrimaryKeyMaker

# Col fields
FOOTNOTES = 'footnotes'
SOURCE = 'source'
LINK = 'link'
DATA_DESCR = 'data description'

# DataSet fields
NAME = 'name'
DESCR = 'descr'
DTYPE = 'dtype'
STYPE = 'stype'
API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COLS = 'cols'
DATA = 'data'
COL_TYPE = 'type'

DEF_JSON_ORIENT = 'index'

TYPE_TO_DATE_FORMAT = {
    (TIME_SERIES, DAILY): '%Y-%m-%d',
    (TIME_SERIES, MONTHLY): '%Y-%m',
    (TIME_SERIES, YEARLY): '%Y'
}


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
        return repr(self)

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def to_json(self) -> dict:
        return {NAME: self.name,
                COL_TYPE: self.type_,
                FOOTNOTES: self.footnotes}

    @classmethod
    def from_json(cls, json_dict):
        return cls(name=json_dict.get(NAME),
                   type_=json_dict.get(COL_TYPE),
                   footnotes=json_dict.get(FOOTNOTES))


class DataSet(object):
    """This class represents a distinct collection of data.

    API responses, user-uploaded data, or merges of two DataSets all
    are parsed and stored as a DataSet.

    Parameters
    ----------
    name : str
        The name of the DataSet.
    descr : str
        A description of the DataSet.
    cols : List[Col]
        A list of the DataSet's columns and metadata about the columns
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
    """

    def __init__(self,
                 name: str,
                 descr: str,
                 dtype: str = None,
                 stype: str = None,
                 our_hdrs: dict = None,
                 api_resp_hdrs: dict = None,
                 cols: List[Col] = None,
                 df: pd.DataFrame or None = None):

        self.name = name
        self.descr = descr

        self.cols = cols
        self.data = df

        self.dtype = dtype
        self.stype = stype

        self.our_hdrs = our_hdrs
        self.api_resp_hdrs = api_resp_hdrs

    @classmethod
    def from_api_call(cls, api_id: str):
        """
        Call an API and return a DataSet from the response.

        Parameters
        ----------
        api_id
            The id of the api to be called.

        Returns
        -------
        DataSet
            Constructed from the API's configuration and API call's response.
        """
        api, resp = call(api_id)

        df = ResponseParser(
            api_id=api_id,
            api=api,
            resp=resp
        ).extract_df()

        df = PrimaryKeyMaker(
            dtype=api.get(DTYPE),
            stype=api.get(STYPE)
        ).set_pk(df)

        col_nms = list(df) if df is not None else None
        footnotes = {SOURCE: api.get(SOURCE) or api.get(NAME),
                     LINK: api.get(LINK) or api.get(URL),
                     DATA_DESCR: api.get(DATA_DESCR, 'unmodified')}
        cols = [Col(name=col_nm, footnotes=footnotes) for col_nm in col_nms]

        return cls(api.get(NAME),
                   api.get(DESCR),
                   dtype=api.get(DTYPE),
                   stype=api.get(STYPE),
                   our_hdrs=api.get('headers'),
                   # the response headers have type "CaseInsensitiveDict"
                   # defined in the requests library. For ease of use,
                   # we translate that to a normal python dict here. Keys
                   # are lower-cased.
                   api_resp_hdrs=dict(resp.headers.lower_items()),
                   cols=cols,
                   df=df)

    @classmethod
    def from_join(cls,
                  name: str,
                  descr: str,
                  dtype: str,
                  stype: str,
                  cols: List[Col],
                  df: pd.DataFrame):
        """
        Used to construct a DataSet after two DataSets' DataFrames have been
        merged.

        Parameters
        ----------
        name
            The name of the resulting DataSet.
        descr
            A description of the resulting DataSet.
        dtype
            The data type of the resulting DataSet.
        stype
            The sub-type of the resulting DataSet.
        cols
            A list of DataSet Cols.
        df
            The resulting DataSet's DataFrame.

        Returns
        -------
        DataSet
        """

        return cls(name,
                   descr,
                   dtype=dtype,
                   stype=stype,
                   cols=cols,
                   df=df)

    @classmethod
    def from_json(cls, ds_json: str):
        """
        Constructs a DataSet from a JSON string.

        Parameters
        ----------
        ds_json : str
            A JSON string.

        Returns
        -------
        DataSet
        """
        ds_json = json.loads(ds_json)
        dtype = ds_json[DTYPE]
        stype = ds_json[STYPE]
        df = pd.read_json(json.dumps(ds_json[DATA]), orient=DEF_JSON_ORIENT)
        df.index = df.index.astype('string')
        if dtype == TIME_SERIES:
            df.index = pd.to_datetime(df.index)
            df.index = df.index.to_period(freq=stype)

        # TODO: the index doesn't get a name from the json
        # find and use the common primary key name for it
        cols = [Col.from_json(col_json) for col_json in ds_json[COLS]]

        for col in cols:
            if col.type_:
                if col.type_ == 'Int64':
                    df[col.name] = df[col.name].astype('float64')
                df[col.name] = df[col.name].astype(col.type_)

        return cls(ds_json[NAME],
                   ds_json[DESCR],
                   dtype=dtype,
                   stype=stype,
                   cols=cols,
                   df=df)

    def __len__(self):
        """
        Returns the number of rows in the data.
        """
        if self.data is None:
            return 0

        return len(self.data.index)

    def __str__(self):
        return self.name

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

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

            DTYPE: self.dtype,
            STYPE: self.stype,

            OUR_HDRS: self.our_hdrs,
            API_RESP_HDRS: self.api_resp_hdrs,

            COLS: self._cols_to_json(),
            DATA: self._data_to_json(),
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
            date_format = TYPE_TO_DATE_FORMAT[(self.dtype, self.stype[1])]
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
            date_format = TYPE_TO_DATE_FORMAT[(self.dtype, self.stype[1])]
            self.data.index = self.data.index.strftime(date_format)

        return self.data.to_csv()
