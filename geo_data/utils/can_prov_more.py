"""
Read state populations and areas per state into our DB.
"""
import sys

import backendcore.data.db_connect as dbc

import geo_data.can_prov_query as cpqry

from geo_data.can_prov_query import CAN_PROV_DB, CAN_PROV_COLLECT

from geo_data.consts import MORE_INFO_URL

from geo_data.can_prov_fields import (
    WIKIDATA_ID,
    MORE_INFO,
)

MAND_ARGS = 1
USAGE = 'can_prov_more.py '  # [2-LETTER STATE]'
# STATE_ARG = 1
BASE_URL = f'{MORE_INFO_URL}/wikidataId'
SAMPLE_URL = f'{BASE_URL}/Q1904'
MORE_INFO_VAL = 'More Info'


def insert_more_info(provs):
    for wid in provs:
        print('.', end='')
        filters = {WIKIDATA_ID: wid}
        # print(f'{filters=}')
        url_suffix = f'{wid}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        # dbc.update_fld(CAN_PROV_DB, CAN_PROV_COLLECT, filters, MORE_INFO,
        #                more_info_val)


def main():
    wids = cpqry.get_wiki_ids()
    print(f'{wids=}')
    insert_more_info(wids)
    print('')


if __name__ == '__main__':
    main()
