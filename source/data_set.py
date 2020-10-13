"""
data_set.py defines the DataSet class, as well as many constants involved
in its use.
"""
import json
import pandas as pd

from source.api import call
from source.constants import NAME, DESCR, DTYPE, STYPE, API_RESP_HDRS, \
    OUR_HDRS, COL_NAMES, DATA, TIME_SERIES, TYPE_TO_DATE_FORMAT
from source.exceptions import UnknownDataSetFormatException
from source.response_parser import ResponseParser
from source.key_maker import PrimaryKeyMaker


class DataSet(object):
    """
    This class holds our representation of a data set,
    which *may* be from an api, or might be created
    by us.
    """

    def __init__(self,
                 name: str,
                 descr: str,
                 dtype: str = None,
                 stype: str = None,
                 df: pd.DataFrame = None):
        """
        """
        self.name = name
        self.descr = descr

        self.col_names = list(df) if df is not None else None
        self.data = df

        self.dtype = dtype
        self.stype = stype

        self.our_hdrs = None
        self.api_resp_hdrs = None

    @classmethod
    def from_api_call(cls, api_id: int):
        """
        Call an API and return a DataSet from the response.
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

        return cls(name=api.get(NAME),
                   descr=api.get(DESCR),
                   dtype=api.get(DTYPE),
                   stype=api.get(STYPE),
                   df=df)

    @classmethod
    def from_join(cls,
                  name: str,
                  descr: str,
                  dtype: str,
                  stype: str,
                  df: pd.DataFrame):
        """
        Initialize a DataFrame from a join of DataSets
        """
        return cls(name, descr, dtype, stype, df)

    def __len__(self):
        """
        Returns the number of rows in the data
        """
        if self.data is None:
            return 0
        elif isinstance(self.data, pd.DataFrame):
            return len(self.data.index)
        else:
            return len(self.data)

    def __str__(self):
        return self.name

    def __repr__(self):
        return json.dumps(self.to_json(), indent=4)

    def convert(self, fmt):
        if fmt == 'json':
            return self.to_json()
        elif fmt == 'csv':
            return self.to_csv()
        else:
            raise UnknownDataSetFormatException(
                f"Cannot convert DataSet:"
                f" unknown format {fmt}."
            )

    def to_json(self) -> dict:
        return {
            NAME: self.name,
            DESCR: self.descr,

            DTYPE: self.dtype,
            STYPE: self.stype,

            API_RESP_HDRS: self.api_resp_hdrs,
            OUR_HDRS: self.our_hdrs,

            COL_NAMES: self.col_names,
            DATA: self._data_to_json(),
        }

    def _data_to_json(self):
        """
        Turn our data field into JSON form.
        """
        if isinstance(self.data, pd.DataFrame):
            df = self.data.copy(deep=True)
            if self.dtype == TIME_SERIES:
                date_format = TYPE_TO_DATE_FORMAT[(self.dtype, self.stype[1])]
                df['date'] = df['date'].dt.strftime(date_format)
            return df.to_dict('list')

        return self.data

    def to_csv(self):
        """
        Return our DataSet's data as a csv-formatted string.
        """
        return self.data.to_csv()
