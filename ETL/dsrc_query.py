"""
This is our interface to our dsrc data.
"""
from copy import deepcopy

from common.constants import (
    FREQ,
    SUCCESS,
)

import backendcore.data.db_connect as dbc
import data.query as qry

import api_data.cat_query as cqry
from api_data.cat_query import A_KNOWN_CAT_CODE  # noqa F401

from ETL.extract import (
    LEG_API,
)
from ETL.dsrc_fields import (
    ACTIVE,
    CAT_CODE,
    CAT_CODE2,
    DESCR,
    DSRC_ID,
    DSRC_TYPE,
    NAME,
    SUBSET,
)

DSRC_DOESNT_EXIST = -2
INVALID_FREQ = -3
INVALID_CAT_CODE = -4

DSRC_COLLECT = 'DataSources'

# DSRC fields
IS_SUBSET_MBR = 1  # marks DSRC a member of a DSRC subset

dsrc_list = None
dsrc_dict = None


def clear_caches():
    print('In clear_caches')
    global dsrc_list
    global dsrc_dict
    dsrc_list = None
    dsrc_dict = None


def _get_filters(
    active_only: bool,
    subset: str,
):
    """
    Assembles the filters for fetching data sources.
    """
    filters = {}
    if active_only:
        filters[ACTIVE] = active_only
    if subset:
        filters[f'{SUBSET}.{subset}'] = IS_SUBSET_MBR
    return filters


def fetch_list(
    active_only: bool = True,
    subset: str = None,
) -> list:
    """
    Fetches data sources. Optionally filter which data sources to fetch with
    the following parameters:
    active_only: If True (default), returns only active data sources.
                 If False, returns active and inactive data sources.
    subset: If None (default), does not filter data sources by what DSRC
               subsets.
               If a string, returns data sources only belonging to the subset.
    """
    global dsrc_list
    if not dsrc_list:
        filters = _get_filters(active_only, subset)
        db_nm = dbc.setup_connection(dbc.DSRC_DB)
        dsrc_list = dbc.select(db_nm, DSRC_COLLECT, filters=filters,
                               no_id=True, sort=dbc.ASC, sort_fld=NAME)
    return deepcopy(dsrc_list)


def fetch_dict(
    active_only: bool = True,
    subset: str = None,
) -> dict:
    """
    Sometimes it is better to get a dict than a list.
    """
    global dsrc_dict
    if not dsrc_dict:
        dsrc_dict = qry.list_to_dict(DSRC_ID, fetch_list(active_only, subset))
    return deepcopy(dsrc_dict)


def fetch_dsrc(dsrc_id: str):
    """
    Fetch the info for one data source by id.
    """
    dsrc_dict = fetch_dict()
    return dsrc_dict.get(dsrc_id)


def get_type(dsrc_id: str):
    """
    Get the dsrc type of a record.
    """
    dsrc_dict = fetch_dict()
    return qry.get_fld(dsrc_dict, dsrc_id, DSRC_TYPE)


def add(dsrc_flds):
    """
    Creates a new data source doc in the db.
    Return DB ID of new record.
    """
    db_nm = dbc.setup_connection(dbc.DSRC_DB)
    if dsrc_exists(dsrc_flds[DSRC_ID]):
        raise ValueError(f'{dbc.DUP} DSRC: {dsrc_flds[DSRC_ID]}')
    elif not cqry.cat_exists(dsrc_flds[CAT_CODE]):
        raise ValueError(f'Invalid category: {dsrc_flds[CAT_CODE]}')
    elif CAT_CODE2 in dsrc_flds:
        if not cqry.cat_exists(dsrc_flds[CAT_CODE2]):
            raise ValueError(f'Invalid category: {dsrc_flds[CAT_CODE2]}')
        elif dsrc_flds[CAT_CODE2] == dsrc_flds[CAT_CODE]:
            raise ValueError('First category cannot be the same as second.')
    ret = dbc.insert_doc(db_nm, DSRC_COLLECT, dsrc_flds)
    return ret


def dsrc_exists(dsrc_id: str):
    """
    Is an DSRC with this id already in the DB?
    Returns True is so, else False.
    """
    dsrc = fetch_dsrc(dsrc_id)
    return dsrc is not None


def delete(dsrc_id: str):
    """
    Deletes an DSRC.
    If the dsrc id doesn't exist,
        return DSRC_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not dsrc_exists(dsrc_id):
        return DSRC_DOESNT_EXIST
    else:
        db_nm = dbc.setup_connection(dbc.DSRC_DB)
        dbc.del_one(db_nm, DSRC_COLLECT,
                    {DSRC_ID: dsrc_id})
        clear_caches()
        return SUCCESS


# For Testing:

TEST_SUBSET = 'KouKou'
TEST_DSRC_ID = '888888888888'
TEST_TYPE = LEG_API
TEST_NAME = 'Personal Saving Rate'
TEST_DESCR = 'Personal Saving Rate'
TEST_FREQ = '1M'
TEST_CAT_CODE = 'MACRO'


TEST_DSRC_FLDS = {
    DSRC_ID: TEST_DSRC_ID,
    DSRC_TYPE: TEST_TYPE,
    ACTIVE: True,
    NAME: TEST_NAME,
    DESCR: TEST_DESCR,
    CAT_CODE: TEST_CAT_CODE,
    FREQ: TEST_FREQ,
    SUBSET: {TEST_SUBSET: IS_SUBSET_MBR},
}


def get_test_data():
    return deepcopy(TEST_DSRC_FLDS)


def main():
    # test caching: the 1st call should print
    # 'Not using cache' while the 2nd prints nothing.
    fetch_list()
    fetch_list()
    fetch_dict()
    fetch_dict()


if __name__ == '__main__':
    main()
