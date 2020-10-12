"""
data_set.py defines the DataSet class, as well as many constants involved
in its use.
"""
import json
import pandas as pd
import numpy as np
from requests.models import Response

from source.api import call
from source.exceptions import APIConfigurationException

NAME = 'name'
DESCR = 'descr'
DTYPE = 'dtype'
STYPE = 'stype'

API_RESP_HDRS = 'api_resp_hdrs'
OUR_HDRS = 'our_hdrs'
COL_NAMES = 'col_names'
DATA = 'data'

COL_HDR_PATH = 'col_hdr_path'
COL_HDR_KIND = 'col_hdr_kind'
DATA_PATH = 'data_path'
DATA_KIND = 'data_kind'

KEY = 'key'
VALUE = 'value'
SEPARATE_LIST = 'separate list'
FIRST_DATA_ELEMENT = 'first data element'
SUBSEQUENT_DATA_ELEMENTS = 'subsequent data elements'

# dtypes
TIME_SERIES = 'time series'
GEOGRAPHIC = 'geographic'
AGE = 'age'

# stypes
DAILY = 'D'
MONTHLY = 'M'
YEARLY = 'Y'
POSTAL_CODE = 'postal code'

DATE = 'date'
TYPE_TO_PRIMARY_KEY = {
    (TIME_SERIES, DAILY): DATE,
    (TIME_SERIES, MONTHLY): DATE,
    (TIME_SERIES, YEARLY): DATE,
    (GEOGRAPHIC, POSTAL_CODE): POSTAL_CODE,
    (AGE, YEARLY): AGE
}

TYPE_TO_DATE_FORMAT = {
    (TIME_SERIES, DAILY): '%Y-%m-%d',
    (TIME_SERIES, MONTHLY): '%Y-%m',
    (TIME_SERIES, YEARLY): '%Y'
}

TOLERANCE = 0.1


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

        df = ResponseHelper(
            api_id=api_id,
            api=api,
            resp=resp
        ).extract_df()

        df = PrimaryKeyHelper(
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

    def to_json(self) -> dict:
        return {
            NAME: self.name,
            DESCR: self.descr,

            DTYPE: self.dtype,
            STYPE: self.stype,

            API_RESP_HDRS: self.api_resp_hdrs,
            OUR_HDRS: self.our_hdrs,

            COL_NAMES: self.col_names,
            DATA: self.data_to_json(),
        }

    def data_to_json(self):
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


class ResponseHelper:
    """
    For parsing an API's response into a pandas DataFrame
    """
    def __init__(self,
                 api_id: int,
                 api: dict,
                 resp: Response):
        self.api_id = api_id
        self.api = api
        self.data_path = api.get(DATA_PATH)
        self.data_kind = api.get(DATA_KIND)
        self.resp_json = resp.json()

    def extract_df(self) -> pd.DataFrame or dict:
        """
        Returns API data as pandas DataFrame
        """
        if self.data_path is None or self.data_kind is None:
            return self.resp_json

        col_names = ColGetter(
            api_id=self.api_id,
            api=self.api,
            resp_json=self.resp_json
        ).get_col_names()

        data_stuff = self._traverse(self.data_path)
        df_dict = self._assemble_df_dict(data_stuff, col_names)

        return pd.DataFrame(df_dict)

    def _traverse(self,
                  data_path: list) -> dict or list:
        x = self.resp_json
        for p in data_path:
            try:
                x = x[p]

            except KeyError:
                raise APIConfigurationException(
                    f"API (id = {self.api_id}) has invalid col_hdr_path."
                )

        return x

    def _assemble_df_dict(self,
                          data_stuff: dict or list,
                          col_names: list) -> dict:

        df_dict = dict()
        if self.data_kind == VALUE:
            for key in col_names:
                df_dict[key] = [x.get(key) for x in data_stuff]

        elif self.data_kind == SUBSEQUENT_DATA_ELEMENTS:
            for i, cn in enumerate(col_names):
                df_dict[cn] = [x[i] for x in data_stuff[1:]]

        elif self.data_kind == SEPARATE_LIST:
            for i, cn in enumerate(col_names):
                df_dict[cn] = [x[i] for x in data_stuff[1:]]

        else:
            raise Exception(f"Unknown data kind: {self.data_kind}.")

        return df_dict


class ColGetter:
    def __init__(self,
                 api_id: int,
                 api: dict,
                 resp_json: dict):
        self.api_id = api_id
        self.col_hdr_path = api.get(COL_HDR_PATH)
        self.col_hdr_kind = api.get(COL_HDR_KIND)
        self.resp_json = resp_json

    def get_col_names(self) -> list:

        if self.col_hdr_path is None:
            raise APIConfigurationException(
                f"Could not build DataSet from "
                f" call to API (id = {self.api_id}):"
                f" no col_hrd_path specified."
            )

        if self.col_hdr_kind is None:
            raise APIConfigurationException(
                f"Could not build DataSet from "
                f" call to API (id = {self.api_id}):"
                f" no col_hrd_kind specified."
            )

        col_stuff = self._traverse(self.col_hdr_path)

        return self._extract(col_stuff)

    def _traverse(self,
                  path: list) -> dict or list:
        x = self.resp_json
        for p in path:
            try:
                x = x[p]

            except KeyError:
                raise APIConfigurationException(
                    f"API (id = {self.api_id}) has invalid col_hdr_path."
                )

        return x

    def _extract(self,
                 col_stuff: dict or list) -> list:
        col_names = []
        if self.col_hdr_kind == SEPARATE_LIST:
            for element in col_stuff:
                col_names.append(element)
        elif self.col_hdr_kind in (KEY, FIRST_DATA_ELEMENT):
            fst_entry = col_stuff[0]
            for key in fst_entry:
                col_names.append(key)
        else:
            raise Exception(f"Unknown col_hdr_kind: {self.col_hdr_kind}.")

        return col_names


class PrimaryKeyHelper:
    """
    The purpose of this class is to find and format a DataSet's primary key.

    The DataSet's data type and sub-type determines how to find and
    format the primary key. Hence this class must be initialized with that
    information.
    """

    def __init__(self,
                 dtype: str,
                 stype: str):
        self.dtype = dtype
        self.stype = stype

    def set_pk(self,
               df: pd.DataFrame) -> pd.DataFrame:
        """
        Find and format the DataFrame's primary key.
        """
        pk = self._find_pk(df)
        return self._format_pk(df, pk)

    def _find_pk(self,
                 df: pd.DataFrame) -> str:
        """
        Among columns with unique values, look for the best fit for the
        DataSet's dtype and stype.
        """
        # look at columns with only unique elements
        cols = [(nm, col) for nm, col in df.items() if self._is_unique(col)]

        # for each column measure distance from ideal primary key
        dists = map(lambda col: (col[0], self._distance(col[1])), cols)

        # remove null measurements
        dists = filter(lambda dist: dist[1] is not None, dists)

        # find the one with minimum dist
        min_col_dist = min(dists,
                           default=None,
                           key=lambda dist: dist[1])

        if not min_col_dist:
            raise Exception("Could not find primary key for DataSet.")

        # from that one, return col the column name
        return min_col_dist[0]

    def _is_unique(self,
                   series: pd.Series):
        """
        If we can't determine if a series is unique, we'll just assume that it
        is.
        """
        try:
            return series.is_unique
        except TypeError:
            return True

    def _distance(self,
                  series: pd.Series) -> float or None:
        """
        """
        if self.dtype == TIME_SERIES:
            return self._time_series_dist(series)
        elif self.dtype == GEOGRAPHIC:
            return self._postal_code_dist(series)
        elif self.dtype == AGE:
            return self._age_dist(series)
        else:
            return None

    def _time_series_dist(self,
                          series: pd.Series) -> float or None:
        """
        Compute closeness to DataSet's period.

        So if the period is "1 year" and the series' values are
        [2018-01-01, 2019-01-01, 2020-01-01] then we should a number
        close to 0. (In this case the value may not be exactly 0,
        because the computation takes account for the fact that "365 days"
        isn't exactly equal to "1 year.")

        But if the period is "1 year" and the series values are
        [1990-01-01, 2000-01-01, 2010-01-01], the return value will be
        near 10.
        """
        try:
            casted_series = series.astype('datetime64[ns]')
        except (ValueError, TypeError):
            # can't convert; therefore column probably isn't the primary key
            return None

        # from each element of the series subtract the next element
        delta = casted_series.subtract(casted_series.shift(-1))

        n = int(self.stype[0])
        p = self.stype[1].upper()
        period = np.timedelta64(n, p)

        dists = abs(delta / period) - 1
        return abs(dists.mean())

    def _postal_code_dist(self,
                          series: pd.Series) -> float or None:
        """
        U.S. Postal codes are either five digits or ten digits w/ dash.

        If it matches this criterion, return 0. Else 1.
        """
        if series.apply(lambda x:
                        x is None
                        or len(x) == 5
                        or (len(x) == 10 and '-' in x)).all():
            return 0

        return None

    def _age_dist(self,
                  series: pd.Series) -> float or None:
        """
        Currently this checks only if the ages are 1 unit apart.
        """
        try:
            casted_series = series.astype('int64')
        except (ValueError, TypeError):
            # can't convert; therefore column probably isn't the primary key
            return None

        # from each element of the series subtract the next element
        delta = casted_series.subtract(casted_series.shift(-1))
        n = int(self.stype[0])
        dists = delta - n

        return dists.mean()

    def _format_pk(self,
                   df: pd.DataFrame,
                   pk: str) -> pd.DataFrame:
        """
        We rename the primary key to a common name to easily
        merge DataFrames later on.
        """
        if self.dtype in (TIME_SERIES, AGE):
            common_pk_nm = TYPE_TO_PRIMARY_KEY[(self.dtype, self.stype[1])]
        else:
            common_pk_nm = TYPE_TO_PRIMARY_KEY[(self.dtype, self.stype)]

        df = df.rename(columns={pk: common_pk_nm})

        self._cast_pk_type(df, common_pk_nm)

        return df

    def _cast_pk_type(self,
                      df: pd.DataFrame,
                      common_pk_nm: str):
        """
        Some pks are most useful when typed.
        """
        if self.dtype == TIME_SERIES:
            df[common_pk_nm] = df[common_pk_nm].astype('datetime64[ns]')
