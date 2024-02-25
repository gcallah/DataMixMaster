"""
Read state populations and areas per state into our DB.
"""
import sys

import backendcore.data.db_connect as dbc

import geo_data.state_query as sqry

from geo_data.state_query import STATE_DB, STATE_COLLECT

from geo_data.consts import MORE_INFO_URL

from geo_data.state_fields import (
    FIPS,
    MORE_INFO,
)

MAND_ARGS = 1
USAGE = 'state_more.py [2-LETTER STATE]'
STATE_ARG = 1
BASE_URL = f'{MORE_INFO_URL}/geoId'
SAMPLE_URL = f'{BASE_URL}/09001'
MORE_INFO_VAL = 'More Info'


def insert_more_info(states):
    for fips in states:
        print('.', end='')
        filters = {FIPS: fips}
        # print(f'{filters=}')
        url_suffix = f'{fips}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        # print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        dbc.update_fld(STATE_DB, STATE_COLLECT, filters, MORE_INFO,
                       more_info_val)


def main():
    states = sqry.get_fips()
    print(f'{states=}')
    insert_more_info(states)
    print('')


if __name__ == '__main__':
    main()
