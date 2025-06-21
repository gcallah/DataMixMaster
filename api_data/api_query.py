"""
This is our interface to our api data.
It will be confusing for a while, while we resolve the difference between this
one and data source API query.
"""
from functools import wraps

import backendcore.data.db_connect as dbc
from backendcore.data.fields import rm_extra_flds

from common.api_consts import (
    ACTIVE,
    API_COLLECT,
    API_ID,
    API_KEY_FLD,
    API_NM,
    API_SUBSET,
    CAT_CODE,
    COL_HDR_PATH,
    CREATE_DATE,
    CREATOR,
    DATA_COL,
    DATA_PATH,
    DESCR,
    DOMAIN,
    DTYPE,
    KEY_TYPE,
    PARAMS,
    STYPE,
    URL,
)
from common.api_consts import CAT_CODE2  # noqa F401
import backendcore.common.time_fmts as tfmt

from data.data_fmts import JSON
from backendcore.data.caching import (
    is_registered,
    get_cache,
    DataCollection,
)
from data.domain import TOTAL

import datasource.data_source as dsrc
import datasource.sources.csv_file as cfsrc
import datasource.sources.csv_url as cusrc
import datasource.sources.dmm_source as dmsrc
import datasource.sources.fred_source as fsrc
import datasource.sources.intrinio_source as isrc
import datasource.sources.ncei_source as nsrc
import datasource.sources.statcan_source as scsrc
import datasource.sources.wbank_source as wsrc
import datasource.url_loader as uldr

import api_data.api_stats as astats
import api_data.api_fields as aflds

API_DB = dbc.API_DB
API_EXISTS = -1
API_DOESNT_EXIST = -2
INVALID_STYPE = -3
INVALID_CAT_CODE = -4
SUCCESS = True


# API fields
IS_SUBSET_MBR = 1  # marks API a member of an API subset

"""
Here we use the factory pattern to create the sub-class of DataSource
we need based on the CREATOR field in the api_info.
"""
CREATOR_MAP = {
    None: dsrc.DataSource,
    cfsrc.CSVFILE: cfsrc.CsvFileSource,
    cusrc.CSVURL: cusrc.CsvUrlSource,
    dmsrc.DMM_CREATOR: dmsrc.DMMSource,
    dsrc.DATASOURCE: dsrc.DataSource,
    fsrc.FRED: fsrc.FredSource,
    isrc.INTRIN: isrc.IntrinSource,
    nsrc.NCEI: nsrc.NceiSource,
    scsrc.STATCAN: scsrc.StatCanSource,
    wsrc.WBANK: wsrc.WBankSource,
}


def dsrc_factory(api_info: dict) -> dsrc.DataSource:
    """
    Build the correct type of DataSource based upon its creator.
    """
    creator = api_info.get(CREATOR, None)
    if creator not in CREATOR_MAP:
        raise KeyError(f'In dsrc_factory, bad {creator=}')
    created = CREATOR_MAP[creator](api_info)
    if not isinstance(created, dsrc.DataSource):
        print(f'Repo create failed for {api_info[API_ID]=}')
        return None
    else:
        return created


class APICollection(DataCollection):
    """
    Add caching of DataSource objects to DataCollection.
    """
    def __init__(self):
        super().__init__(API_DB, API_COLLECT, key_fld=API_ID, sort_fld=API_NM)
        self.dsrcs = {}
        self.short_dsrcs = {}
        filters = _get_filters(active_only=True)
        self.fetch_dict(filters)
        # and add cache of abbreviated records for frontend
        for api_id, api_info in self.data_dict.items():
            self.dsrcs[api_id] = self._create_dsrc(api_info)
            self.short_dsrcs[api_id] = rm_extra_flds(aflds.get_flds(),
                                                     api_info)

    def test_init(self):
        super().__init__(API_DB, API_COLLECT, key_fld=API_ID, sort_fld=API_NM)
        self.dsrcs = {}

    def _create_dsrc(self, api_info):
        """
        If API_ID not present, KeyError will be raised.
        We use the factory from above to determine which type
        of DataSource we need.
        """
        try:
            new_dsrc = dsrc_factory(api_info)
        except Exception as err:
            raise ValueError(f'Exception in dsrc_factory: {str(err)}')
        api_id = new_dsrc.get_id()
        if not api_id:
            raise ValueError('Attempt to add an API without an API_ID.')
        self.dsrcs[api_id] = new_dsrc
        return new_dsrc

    def add(self, api_info: dict, user: str, phrase: str):
        # _create_dsrc has the data checking, so do that first
        api_info[CREATE_DATE] = tfmt.get_today()
        dsrc = self._create_dsrc(api_info)
        dsrc.to_db(phrase, user)
        api_info[API_ID] = dsrc.get_id()
        api_info[KEY_TYPE] = dsrc.get(KEY_TYPE)
        self._add_to_cache(api_info)
        return dsrc

    def fetch_obj_by_key(self, api_id):
        return self.dsrcs.get(api_id, None)

    def fetch_short_dict(self):
        return self.short_dsrcs


def needs_api_cache(fn):
    """
    Should be used to decorate any function that uses APICollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print('In real needs_api_cache')
        if not is_registered(API_COLLECT):
            APICollection()  # self-registers
        return fn(*args, **kwargs)
    return wrapper


def _get_filters(
    active_only: bool = True,
    subset_nm: str = None,
    other_filts=None,
):
    """
    Assembles the filters for fetching APIs.
    """
    if other_filts:
        filters = other_filts
    else:
        filters = {}
    if active_only:
        filters[ACTIVE] = active_only
    if subset_nm:
        filters[f'{API_SUBSET}.{subset_nm}'] = IS_SUBSET_MBR
    return filters


@needs_api_cache
def fetch_list(
    active_only: bool = True,
    subset_nm: str = None,
) -> list:
    """
    Fetches APIs. Optionally filter which APIs to fetch with the
    following parameters:

    active_only: If True (default), returns only active APIs.
                 If False, returns active and inactive APIs.
    subset_nm: If None (default), does not filter APIs by what API subsets.
               If a string, returns APIs only belonging to the subset.
    """
    filters = _get_filters(active_only, subset_nm)
    print(f'{filters=}')
    return get_cache(API_COLLECT).fetch_list(filters=filters)


@needs_api_cache
def fetch_short_dict():
    return get_cache(API_COLLECT).fetch_short_dict()


@needs_api_cache
def clear_cache():
    return get_cache(API_COLLECT).clear_cache()


@needs_api_cache
def empty_cache():
    return get_cache(API_COLLECT).empty_cache()


@needs_api_cache
def fetch_by_key(api_id: str):
    """
    Fetch the info for one API by id.
    """
    return get_cache(API_COLLECT).fetch_by_key(api_id)


@needs_api_cache
def fetch_obj_by_key(api_id: str):
    """
    Fetch the info for one API by id.
    """
    return get_cache(API_COLLECT).fetch_obj_by_key(api_id)


def fetch_API(api_id: str):
    """
    Deprecated. Use the above func.
    """
    return fetch_by_key(api_id)


@needs_api_cache
def fetch_dict(
    active_only: bool = True,
    subset_nm: str = None,
) -> dict:
    """
    Sometimes it is better to get a dict than a list.
    """
    filters = _get_filters(active_only, subset_nm)
    return get_cache(API_COLLECT).fetch_dict(filters=filters)


def fetch_IDs():
    apis = fetch_dict()
    return list(apis.keys())


def select(filters, proj=[], active_only=True):
    """
    This one is used mostly (?) in batch jobs, so not sure if it
    is worth bringing under the caching scheme.
    """
    filters = _get_filters(active_only, None, other_filts=filters)
    return dbc.select(API_DB, API_COLLECT, filters=filters,
                      proj=proj, no_id=True)


@needs_api_cache
def add(api_flds, source=None, user=None, phrase=None):
    """
    Creates a new API doc in the cache.
    Freq errors should be checked before calling this!
    """
    if source:
        api_flds[CREATOR] = source
    return get_cache(API_COLLECT).add(api_flds, user=user, phrase=phrase)


@needs_api_cache
def update(api_id, api_flds):
    return get_cache(API_COLLECT).update(api_id, api_flds)


@needs_api_cache
def exists(api_id: str):
    """
    Is an API with this id already in the DB?
    Returns True is so, else False.
    """
    return get_cache(API_COLLECT).exists(api_id)


@needs_api_cache
def delete(api_id: str):
    """
    Deletes an API.
    """
    return get_cache(API_COLLECT).delete(api_id)


@needs_api_cache
def get_ds_freq(dsrc_id: str) -> dict:
    data_src = get_cache(API_COLLECT).fetch_obj_by_key(dsrc_id)
    if data_src:
        return data_src.get_freq()
    else:
        return None


@needs_api_cache
def get_ds_start_date(dsrc_id: str) -> dict:
    data_src = get_cache(API_COLLECT).fetch_obj_by_key(dsrc_id)
    if data_src:
        return data_src.get_start_date()
    else:
        return None


@needs_api_cache
def get_ds_end_date(dsrc_id: str) -> dict:
    data_src = get_cache(API_COLLECT).fetch_obj_by_key(dsrc_id)
    if data_src:
        return data_src.get_end_date()
    else:
        return None


@needs_api_cache
def get_data_source_data(dsrc_id: str) -> dict:
    print(f'{get_data_source_data=}')
    data_src = get_cache(API_COLLECT).fetch_obj_by_key(dsrc_id)
    if not data_src:
        return None
    else:
        data = data_src.get_data()
        error = not data
        if not data_src.is_temp_data():
            astats.update_stats_for_api(dsrc_id, error=error)
        return data


@needs_api_cache
def get_data_source_url(dsrc_id: str) -> str:
    """
    Calls url loader to get the complete url fetched by a datasource
    """
    data_src = get_cache(API_COLLECT).fetch_obj_by_key(dsrc_id)
    if not data_src:
        return None
    else:
        return uldr.build_full_url(data_src)


def main():
    print(fetch_IDs())


if __name__ == '__main__':
    main()


# For Testing:

TEST_SERIES_ID = "PSAVERT"

TEST_SUBSET = 'KouKou'
TEST_API_ID = '9999999999999'
TEST_API_NM = 'Personal Saving Rate'
TEST_DESCR = 'Personal Saving Rate'
TEST_DTYPE = 'time series'
TEST_STYPE = '1M'
TEST_COL_HDR_PATH = [
    {
        "struct": "dict",
        "type": "value",
        "pos_type": "single",
        "pos": "observations"
    },
    {
        "struct": "list",
        "pos_type": "any"
    },
    {
        "struct": "dict",
        "type": "key",
        "pos_type": "all"
    }
]
TEST_DATA_PATH = [
    {
        "struct": "dict",
        "type": "value",
        "pos_type": "single",
        "pos": "observations"
    },
    {
        "struct": "list",
        "pos_type": "all"
    },
    {
        "struct": "dict",
        "type": "value",
        "pos_type": "all"
    }
]
TEST_URL = 'https://api.stlouisfed.org/fred/series/observations'
TEST_PARAMS = {
    fsrc.SERIES_ID: TEST_SERIES_ID,
    API_KEY_FLD: "26892ccbc0c367e7cbd799c6181ee8d6",
    fsrc.FILE_TYPE_FLD: JSON
}
TEST_CAT_CODE = 'MACRO'


TEST_API_FLDS = {
    ACTIVE: True,
    API_ID: TEST_API_ID,
    API_SUBSET: {TEST_SUBSET: IS_SUBSET_MBR},
    API_NM: TEST_API_NM,
    DESCR: TEST_DESCR,
    DOMAIN: TOTAL,
    CAT_CODE: TEST_CAT_CODE,
    DTYPE: TEST_DTYPE,
    STYPE: TEST_STYPE,
    COL_HDR_PATH: TEST_COL_HDR_PATH,
    DATA_PATH: TEST_DATA_PATH,
    PARAMS: TEST_PARAMS,
    fsrc.SERIES_ID: TEST_SERIES_ID,
    URL: TEST_URL,
    DATA_COL: 'value',
}

TEST_API_DATA = {
    'realtime_start': '2025-01-14',
    'realtime_end': '2025-01-14',
    'observation_start': '1600-01-01',
    'observation_end': '9999-12-31',
    'units': 'lin', 'output_type': 1,
    'file_type': 'json',
    'order_by': 'observation_date',
    'sort_order': 'asc',
    'count': 791,
    'offset': 0,
    'limit': 10000,
    'observations': [
        {'realtime_start': '2025-01-14', 'realtime_end': '2025-01-14',
         'date': '1959-01-01', 'value': '11.3'},
        {'realtime_start': '2025-01-14', 'realtime_end': '2025-01-14',
         'date': '1959-02-01', 'value': '10.6'},
        {'realtime_start': '2025-01-14', 'realtime_end': '2025-01-14',
         'date': '1959-03-01', 'value': '10.3'}
    ]
}
