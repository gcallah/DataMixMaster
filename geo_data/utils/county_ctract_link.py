"""
Insert census tract link into county records.
"""
import data.db_connect as dbc

from common.fields import ORIGIN

import geo_data.county_query as cqry

USAGE = 'county_ctract_link.py'
BASE_URL = '$ORIGIN/misc/CensusTracts/results?county='
CTRACT_FLD = 'census_tract_link'
CTRACT_STR = 'Census Tracts'


def insert_ctract_link():
    for ctract in cqry.fetch_state_codes():
        ctract_link = f'{BASE_URL}{ctract}'
        print(f'{ctract_link=}')
        fld_val = f'[{COUNTY_STR}]({ctract_link})'
        print(f'{fld_val=}')
        dbc.update_fld(cqry.COUNTY_DB, cqry.COUNTY_COLLECT,
                       {'code': state},
                       COUNTY_FLD, fld_val)


def main():
    insert_ctract_link()


if __name__ == '__main__':
    main()
