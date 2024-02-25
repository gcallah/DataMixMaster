"""
Read county populations and areas per state into our DB.
"""
import sys

import backendcore.data.db_connect as dbc

import geo_data.state_query as sqry
import geo_data.county_query as ctqry

from geo_data.consts import MORE_INFO_URL

from geo_data.county_query import COUNTY_DB, COUNTY_COLLECT
from geo_data.county_fields import (
    FIPS,
    MORE_INFO,
    STATE,
)

MAND_ARGS = 1
USAGE = 'county_more.py [2-LETTER STATE]'
STATE_ARG = 1
BASE_URL = f'{MORE_INFO_URL}/geoId'
SAMPLE_URL = f'{BASE_URL}/09001'
MORE_INFO_VAL = 'More Info'


def insert_more_info(counties):
    for county in counties:
        print('.', end='')
        fips = county[FIPS]
        filters = {FIPS: fips}
        # print(f'{filters=}')
        url_suffix = f'{fips}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        # print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        # print(f'{more_info_val=}')
        dbc.update_fld(COUNTY_DB, COUNTY_COLLECT, filters, MORE_INFO,
                       more_info_val)


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    print(f'Running county more info load for {state=}')
    assert sqry.state_exists(state)
    counties = ctqry.fetch_list_by_state(state)
    # print(f'{counties=}')
    insert_more_info(counties)
    print('')


if __name__ == '__main__':
    main()
