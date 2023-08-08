"""
This is our interface to our census tract data.
"""
from copy import deepcopy

import data.db_connect as dbc
import data.query as qry

from geo_data.census_tract_fields import (
    CENSUS_TRACT,
    COUNTY_CODE,
)

SUCCESS = 0
CTRACT_DOESNT_EXIST = -2

CTRACT_DB = dbc.GEO_DB
CTRACT_COLLECT = 'USCensusTracts'

ctract_list = None
ctract_dict = None


def fetch_list():
    """
    Fetch all census tracts: returns a list
    """
    global ctract_list
    if not ctract_list:
        print('Loading census tracts.')
        db_nm = dbc.setup_connection(CTRACT_DB)
        ctract_list = dbc.fetch_all(db_nm, CTRACT_COLLECT, no_id=True,
                                    sort=dbc.ASC, sort_fld=CENSUS_TRACT)
        print('Done loading census tracts.')
    return deepcopy(ctract_list)


def fetch_dict():
    global ctract_dict
    if not ctract_dict:
        ctracts = fetch_list()
        ctract_dict = qry.list_to_dict(CENSUS_TRACT, ctracts)
    return deepcopy(ctract_dict)


def fetch_by_county(county_code):
    by_county = {}
    ctracts = fetch_dict()
    for ctract in ctracts:
        if ctracts[ctract][COUNTY_CODE] == county_code:
            by_county[ctract] = ctracts[ctract]
    return by_county


def fetch_by_code(code):
    ctracts = fetch_dict()
    return ctracts.get(code, None)


def get_codes():
    ctracts = fetch_dict()
    return list(ctracts.keys())


"""
Right now add and del are only used by tests, and
so don't need tests themselves.
"""
TEST_CTRACT_CODE = '01009050200'
TEST_COUNTY_CODE = '01009'

TEST_CTRACT = {
    CENSUS_TRACT: TEST_CTRACT_CODE,
    COUNTY_CODE: TEST_COUNTY_CODE,
}


def add(ctract_dict):
    db_nm = dbc.setup_connection(CTRACT_DB)
    return dbc.insert_doc(db_nm, CTRACT_COLLECT, ctract_dict)


def delete(ctract):
    db_nm = dbc.setup_connection(CTRACT_DB)
    return dbc.del_one(db_nm, CTRACT_COLLECT, {CENSUS_TRACT: ctract})


def preload():
    # This is a big table, so pre-load it.
    global ctract_list
    ctract_list = fetch_list()
    global ctract_dict
    ctract_dict = fetch_dict()


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of census tract data module.")
    print(f'{get_codes()=}')


if __name__ == '__main__':
    main()
