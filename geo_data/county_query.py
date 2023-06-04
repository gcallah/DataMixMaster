"""
This is our interface to our county data.
We never expect our users to add or delete county,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.county_fields import (
    FIPS, FIPS_LEN, COUNTY_NM, STATE,
    POP2020, AREA, CSA,
)

SUCCESS = 0
COUNTY_DOESNT_EXIST = -2

COUNTY_DB = dbc.GEO_DB
COUNTY_COLLECT = 'USCounties'
# We're leaving FIPS_CODE as an alias for the moment:
FIPS_CODE = FIPS
STATE_LEN = 2

TEST_STATE = 'CT'

TEST_COUNTY = {
    STATE: TEST_STATE,
    COUNTY_NM: 'Xanadu',
    FIPS: '9' * FIPS_LEN,
}


def fetch_counties(state=None):
    """
    Fetch all counties: returns a dict keyed by fips
    """
    filters = {}
    if state:
        filters = {STATE: state}
    db_nm = dbc.setup_connection(COUNTY_DB)
    county_list = dbc.select(db_nm, COUNTY_COLLECT, no_id=True,
                             filters=filters,
                             sort=dbc.ASC, sort_fld=COUNTY_NM)
    county_dict = {}
    for county in county_list:
        county_dict[county[FIPS]] = {
            STATE: county.get(STATE, ''),
            COUNTY_NM: county.get(COUNTY_NM, ''),
            POP2020: county.get(POP2020, 'NA'),
            AREA: county.get(AREA, 'NA'),
            CSA: county.get(CSA, 'NA'),
        }
    return county_dict


def fetch_county_by_fips(fips: str) -> dict:
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.fetch_one(db_nm, COUNTY_COLLECT, no_id=True,
                         filters={FIPS: fips})


def fetch_counties_by_state():
    """
    This will return a dictionary of counties organized by state.
    """
    state_dict = {}
    counties = fetch_counties()
    for fips in counties:
        this_county = {
            fips: counties[fips][COUNTY_NM]
        }
        this_state = counties[fips][STATE]
        if this_state not in state_dict:
            state_dict[this_state] = this_county
        else:
            state_dict[this_state].update(this_county)
    return state_dict


def fetch_state_counties(state: str) -> list:
    db_nm = dbc.setup_connection(COUNTY_DB)
    county_list = dbc.select(db_nm, COUNTY_COLLECT, no_id=True,
                             filters={STATE: state})
    return county_list


def get_state_fips_list(state: str) -> list:
    counties = fetch_state_counties(state)
    fips_list = []
    for county in counties:
        fips_list.append(county[FIPS])
    return fips_list


"""
Right now add and del county are only used by tests, and
so don't need tests themselves.
"""

TEST_FIPS = '0' * FIPS_LEN
TEST_COUNTY = {
    FIPS: TEST_FIPS,
    COUNTY_NM: 'Marin',
    STATE: TEST_STATE,
    POP2020: 2400,
    AREA: 54.3,
    CSA: 'Boondocks',
}


def add_county(county_dict):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.insert_doc(db_nm, COUNTY_COLLECT, county_dict)


def del_county(fips):
    db_nm = dbc.setup_connection(COUNTY_DB)
    return dbc.del_one(db_nm, COUNTY_COLLECT, {FIPS: fips})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of county data module.")
    print(f'{fetch_counties("CT")=}')
    # print(f'{fetch_counties_by_state()=}')
    print(f'\n\n{fetch_state_counties("CT")=}')
    # print(f'{get_state_fips_list("CT")=}')


if __name__ == '__main__':
    main()
