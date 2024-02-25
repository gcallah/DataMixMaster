"""
This is our interface to our county data.
We never expect our users to add or delete county,
so we make no provisions for that.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc
import data.query as qry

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


def fetch_dict():
    global county_dict
    if not county_dict:
        counties = fetch_list()
        county_dict = qry.list_to_dict(FIPS, counties)
    return deepcopy(county_dict)


def fetch_by_state(state: str) -> dict:
    counties = fetch_dict()
    return qry.fetch_by_fld_val(STATE, state, counties)


def fetch_by_code(code: str) -> dict:
    counties = fetch_dict()
    return counties.get(code, None)


def fetch_by_fips(fips: str) -> dict:
    """
    This exists until we can eliminate this name everywhere.
    """
    return fetch_by_code(fips)


def fetch_list_by_state(state: str) -> list:
    """
    This is only employed in one batch job, so...
    until we need it elsewhere, no sense optimizing it.
    """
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
    """
    This one is a little different than most get_choices, since
    it is organized by state. So we can't use query.py's get_choices.
    """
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
    counties = fetch_list_by_state(state)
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
    print(f'{fetch_dict()=}')
    print(f'\n\n{fetch_by_state("CT")=}')


if __name__ == '__main__':
    main()
