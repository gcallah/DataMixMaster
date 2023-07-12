"""
This is our interface to our county data.
We never expect our users to add or delete county,
so we make no provisions for that.
"""
from copy import deepcopy

import data.db_connect as dbc

from geo_data.county_fields import (
    AREA,
    COUNTY_NM,
    CSA,
    FIPS,
    FIPS_LEN,
    MORE_INFO,
    POP2020,
    STATE,
)

SUCCESS = 0
COUNTY_DOESNT_EXIST = -2

COUNTY_DB = dbc.GEO_DB
COUNTY_COLLECT = 'USCounties'
# We're leaving FIPS_CODE as an alias for the moment:
FIPS_CODE = FIPS
STATE_LEN = 2

TEST_STATE = 'CT'

county_dict = None
county_list = None
choices = None


def fetch_list():
    """
    Fetch all counties: returns a list
    """
    global county_list
    if not county_list:
        db_nm = dbc.setup_connection(COUNTY_DB)
        county_list = dbc.select(db_nm, COUNTY_COLLECT, no_id=True,
                                 sort=dbc.ASC, sort_fld=COUNTY_NM)
    return deepcopy(county_list)


def filter_by_state(state: str, this_dict: dict) -> dict:
    del_list = []
    for fips in this_dict:
        if this_dict[fips][STATE] != state:
            del_list.append(fips)
    for fips in del_list:
        del this_dict[fips]
    return this_dict


def fetch_dict(state=None):
    global county_dict
    if not county_dict:
        counties = fetch_list()
        county_dict = dbc.list_to_dict(FIPS, counties)
    this_dict = deepcopy(county_dict)
    if state is not None:
        this_dict = filter_by_state(state, this_dict)
    return this_dict


def fetch_by_fips(fips: str) -> dict:
    counties = fetch_dict()
    return counties.get(fips, None)


def fetch_by_state(state: str) -> list:
    db_nm = dbc.setup_connection(COUNTY_DB)
    county_list = dbc.select(db_nm, COUNTY_COLLECT, no_id=True,
                             filters={STATE: state})
    return county_list


def get_fips() -> list:
    fips = []
    counties = fetch_list()
    for county in counties:
        fips.append(county[FIPS])
    return fips


def get_choices() -> dict:
    global choices
    if not choices:
        choices = {}
        counties = fetch_list()
        for county in counties:
            state = county[STATE]
            if state not in choices:
                choices[state] = {}
            choices[state][county[FIPS]] = county[COUNTY_NM]
    return choices


def get_state_fips_list(state: str) -> list:
    counties = fetch_by_state(state)
    fips_list = []
    for county in counties:
        fips_list.append(county[FIPS])
    return fips_list


def get_county_nm(fips: str):
    county = fetch_by_fips(fips)
    if county:
        return county[COUNTY_NM]
    else:
        return None


"""
Right now add and del county are only used by tests, and
so don't need tests themselves.
"""

TEST_FIPS = '0' * FIPS_LEN
TEST_COUNTY_NM = 'Marin'
TEST_COUNTY = {
    FIPS: TEST_FIPS,
    COUNTY_NM: TEST_COUNTY_NM,
    STATE: TEST_STATE,
    POP2020: 2400,
    AREA: 54.3,
    CSA: 'Boondocks',
    MORE_INFO: 'These are the boonies',
}


def add(county_dict):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.insert_doc(db_nm, COUNTY_COLLECT, county_dict)


def delete(fips):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.del_one(db_nm, COUNTY_COLLECT, {FIPS: fips})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of county data module.")
    print(f'{fetch_dict("CT")=}')
    print(f'\n\n{fetch_by_state("CT")=}')


if __name__ == '__main__':
    main()
