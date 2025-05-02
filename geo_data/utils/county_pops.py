"""
Read county populations and areas per state into our DB.
"""
import sys
import csv

# import backendcore.data.db_connect as dbc

# import geo_data.state_query as sqry

import geo_data.county_fields
"""
from geo_data.county_fields import (
    STATE,
    COUNTY_NM,
    POP2020,
    AREA,
    CSA,
)
"""

from geo_data.utils.check_if_prod import check_db

"""

COUNTY_DB = 'foo'  # dbc.GEO_DB
COUNTY_COLLECT = 'USCounties'

MAND_ARGS = 2
USAGE = 'county_pops.py [2-LETTER STATE] [CSV_FILE]'
STATE_ARG = 1
FILENM_ARG = 2


COUNTY_POS = 0
STATE_POS = 1
POP_POS = 2
AREA_POS = 3
CSA_POS = 4


def parse_input(filenm):
    counties = []
    with open(filenm, newline='') as f:
        reader = csv.reader(f, delimiter='\t')
        for row in reader:
            county = {}
            county[COUNTY_NM] = row[COUNTY_POS]
            county[POP2020] = row[POP_POS]
            county[AREA] = row[AREA_POS]
            if len(row) > CSA_POS:
                county[CSA] = row[CSA_POS]
            else:
                county[CSA] = ''
            counties.append(county)
    return counties


def fix_pop(pop: str) -> int:
    fixed = pop.strip("'")
    fixed = fixed.replace(',', '')
    return int(fixed)


def fix_area(area: str) -> float:
    fixed = area.strip("'")
    fixed = fixed.replace(',', '')
    return float(fixed)


def fix_county(county: str) -> str:
    county.strip()
    if (not county.endswith('City')
            and not county.endswith('city')
            and not county.endswith('Parish')
            and not county.endswith('Columbia')
            and not county.endswith('of')):
        county += ' County'
    return county


def insert_new_flds(state, counties):
    filters = {STATE: state}
    for county in counties:
        filters = filters | {COUNTY_NM: fix_county(county[COUNTY_NM])}
        update_dict = {
            POP2020: fix_pop(county[POP2020]),
            AREA: fix_area(county[AREA]),
            CSA: county[CSA],
        }
        # print(f'Going to update {COUNTY_DB=}, '
        #       + f'{COUNTY_COLLECT=}, with {filters=} and {update_dict=}')
        # ret = dbc.update_doc(COUNTY_DB, COUNTY_COLLECT, filters, update_dict)
        # print(f'{ret.matched_count=}')
        # print(f'{ret.modified_count=}')
"""


def main():
    check_db()
    exit(1)
"""
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    print(f'Running county load for {state=}')
    # assert sqry.exists(state)
    filenm = sys.argv[FILENM_ARG]
    counties = parse_input(filenm)
    # print(f'{counties=}')
    # insert_new_flds(state, counties)
"""


if __name__ == '__main__':
    main()
