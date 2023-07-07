"""
Read county populations and areas per state into our DB.
"""
import sys

import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo
import datasource.data_repos.us_county_repo as uscrepo

from geo_data.county_query import COUNTY_DB, COUNTY_COLLECT
from geo_data.county_fields import (
    COUNTY_NM,
    FIPS,
    MORE_INFO,
    STATE,
)

MAND_ARGS = 1
USAGE = 'county_more.py [2-LETTER STATE]'
STATE_ARG = 1
BASE_URL = 'https://en.wikipedia.org/wiki'
SAMPLE_URL = f'{BASE_URL}/Fairfield_County%2C_Connecticut'
COMMA = '%2C'
MORE_INFO_VAL = 'More Info'


def fix_county_nm(county_nm):
    # 'Parish' to run Louisiana.
    # if not county_nm.endswith('Parish'):
    if not county_nm.endswith('County'):
        return None
    else:
        return county_nm.replace(' ', '_')


def insert_more_info(state_nm, counties):
    for fips in counties:
        filters = {FIPS: fips}
        print(f'{filters=}')
        county_nm = counties[fips][COUNTY_NM]
        county_nm = fix_county_nm(county_nm)
        if not county_nm:
            continue
        print(f'{county_nm=}')
        url_suffix = f'{county_nm}{COMMA}_{state_nm}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        dbc.update_fld(COUNTY_DB, COUNTY_COLLECT, filters, MORE_INFO,
                      more_info_val)


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    print(f'Running county more info load for {state=}')
    assert srepo.state_exists(state)
    state_nm = srepo.get_state_nm(state)
    print(f'{state_nm=}')
    counties = uscrepo.fetch_counties_by_state(state)
    print(f'{counties=}')
    insert_more_info(state_nm, counties)


if __name__ == '__main__':
    main()
