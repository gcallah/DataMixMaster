"""
This is our interface to our county data.
We never expect our users to add or delete county,
so we make no provisions for that.
"""
from functools import wraps

import backendcore.data.db_connect as dbc
from backendcore.data.caching import (
    get_cache,
    is_registered,
    DataCollection,
)

from common.api_consts import (
    MISC,
    RESULTS,
)

from common.fields import (
    ORIGIN,
)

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

CENSUS_TRACT_FLD_NM = 'census_tract_link'
CENSUS_TRACT_LINK = f'{ORIGIN}/{MISC}/Census_Tracts/{RESULTS}?county_code'
# closing link paren left open!
CT_FLD_VAL = f'[Census Tracts]({CENSUS_TRACT_LINK}'


TEST_STATE = 'CT'

choices = {}


class CountyCollection(DataCollection):
    def __init__(self):
        super().__init__(COUNTY_DB, COUNTY_COLLECT, key_fld=FIPS_CODE,
                         sort_fld=COUNTY_NM)

    def _post_fetch(self):
        # fill in census tract links.
        for county in self.data_list:
            # closing link paren added!
            county[CENSUS_TRACT_FLD_NM] = f'{CT_FLD_VAL}={county[FIPS]})'


def needs_county_cache(fn):
    """
    Should be used to decorate any function that uses DataCollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not is_registered(COUNTY_COLLECT):
            CountyCollection()  # self-registers
        return fn(*args, **kwargs)
    return wrapper


@needs_county_cache
def fetch_list():
    """
    Fetch all counties: returns a list
    """
    return get_cache(COUNTY_COLLECT).fetch_list()


@needs_county_cache
def fetch_dict():
    return get_cache(COUNTY_COLLECT).fetch_dict()


@needs_county_cache
def fetch_by_state(state: str) -> dict:
    return get_cache(COUNTY_COLLECT).fetch_by_fld_val(STATE, state)


@needs_county_cache
def fetch_by_code(code: str) -> dict:
    return get_cache(COUNTY_COLLECT).fetch_by_key(code)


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
    counties = fetch_by_state(state)
    print(counties)
    fips_list = []
    for county in counties:
        print(county)
        fips_list.append(counties[county][FIPS])
    return fips_list


def get_county_nm(fips: str):
    county = fetch_by_code(fips)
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


@needs_county_cache
def add(county_dict):
    return get_cache(COUNTY_COLLECT).add(county_dict)


@needs_county_cache
def delete(fips):
    return get_cache(COUNTY_COLLECT).delete(fips)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of county data module.")
    print(f'{fetch_dict()=}')
    print(f'\n\n{fetch_by_state("CT")=}')


if __name__ == '__main__':
    main()
