"""
Read province populations and areas per state into our DB.
"""
import csv

import backendcore.data.db_connect as dbc
import backendcore.data.fields as cflds

from geo_data.can_prov_query import CAN_PROV_DB, CAN_PROV_COLLECT, get_choices
from geo_data.can_prov_fields import (
    CAN_PROV_CODE,
)

LINK_TEXT = 'Our provincial data'
SERVER = '$ORIGIN'
FUNCTION = 'Report'
FILTER = 'filter_province'


def create_link(prov_code):
    # Assemble the various parts of the data source link.
    return f'{SERVER}/{FUNCTION}?{FILTER}={prov_code}'


def insert_new_flds(provinces):
    db_nm = dbc.setup_connection(CAN_PROV_DB)
    for prov_code in provinces:
        filters = {CAN_PROV_CODE: prov_code}
        link = create_link(prov_code)
        update_dict = {
            cflds.DSRC_LINK: f'[{LINK_TEXT}]({link})',
        }
        print(f'Going to update {db_nm}.{CAN_PROV_COLLECT}, '
              + f'with {filters=} and {update_dict=}')
        ret = dbc.update_doc(CAN_PROV_DB, CAN_PROV_COLLECT,
                             filters, update_dict)
        # print(f'{ret.matched_count=}')
        # print(f'{ret.modified_count=}')


def main():
    print('Running insert provincial data source link.')
    provinces = get_choices().keys()
    print(f'{provinces=}')
    insert_new_flds(provinces)


if __name__ == '__main__':
    main()
