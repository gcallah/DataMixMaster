"""
Read ctract populations and areas per state into our DB.
"""
import sys

import backendcore.data.db_connect as dbc

from geo_data.consts import MORE_INFO_URL

import geo_data.census_tract_query as ctqry

from geo_data.census_tract_query import CTRACT_DB, CTRACT_COLLECT
from geo_data.census_tract_fields import (
    CENSUS_TRACT,
    MORE_INFO,
)

USAGE = 'ctract_more.py'
BASE_URL = f'{MORE_INFO_URL}/geoId'
SAMPLE_URL = f'{BASE_URL}/09001245400'
MORE_INFO_VAL = 'More Info'


def insert_more_info(ctracts):
    for ctract in ctracts:
        print('.', end='')
        filters = {CENSUS_TRACT: ctract}
        # print(f'{filters=}')
        more_info_url = f'{BASE_URL}/{ctract}'
        # print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        # print(f'{more_info_val=}')
        dbc.update_fld(CTRACT_DB, CTRACT_COLLECT, filters, MORE_INFO,
                       more_info_val)


def main():
    ctracts = ctqry.get_codes()
    print(f'{ctracts=}')
    insert_more_info(ctracts)


if __name__ == '__main__':
    main()
