"""
Read province populations and areas per state into our DB.
"""
import csv

import backendcore.data.db_connect as dbc

from geo_data.can_prov_query import CAN_PROV_DB, CAN_PROV_COLLECT
from geo_data.can_prov_fields import (
    CAN_PROV_CODE,
    GDP,
    POP2022,
)

CAN_PROV_POS = 0
GDP_POS = 1
POP_POS = 3


def parse_input(filenm):
    provinces = []
    with open(filenm, newline='') as f:
        reader = csv.reader(f, delimiter='\t')
        for row in reader:
            province = {}
            province[CAN_PROV_CODE] = row[CAN_PROV_POS]
            province[POP2022] = row[POP_POS]
            province[GDP] = row[GDP_POS]
            provinces.append(province)
    return provinces


def fix_fld(fld: str) -> int:
    fixed = fld.strip("'")
    fixed = fixed.replace(',', '')
    return int(fixed)


def insert_new_flds(provinces):
    db_nm = dbc.setup_connection(CAN_PROV_DB)
    for province in provinces:
        filters = {CAN_PROV_CODE: province[CAN_PROV_CODE]}
        update_dict = {
            POP2022: fix_fld(province[POP2022]),
            GDP: fix_fld(province[GDP]),
        }
        print(f'Going to update {db_nm=}, '
              + f'{db_nm=}, with {filters=} and {update_dict=}')
        ret = dbc.update_doc(CAN_PROV_DB, CAN_PROV_COLLECT,
                             filters, update_dict)
        # print(f'{ret.matched_count=}')
        # print(f'{ret.modified_count=}')


filenm = '../raw_data/CanProvinces.csv'


def main():
    print('Running province load.')
    provinces = parse_input(filenm)
    print(f'{provinces=}')
    insert_new_flds(provinces)


if __name__ == '__main__':
    main()
