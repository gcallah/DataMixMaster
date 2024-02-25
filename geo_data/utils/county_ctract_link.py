"""
Insert census tract link into county records.
"""
import backendcore.data.db_connect as dbc

from backendcore.data.fields import ORIGIN

from geo_data.consts import FIPS
import geo_data.county_fields as cflds
import geo_data.county_query as cqry

USAGE = 'county_ctract_link.py'
BASE_URL = f'{ORIGIN}/misc/CensusTracts/results?county_code='
CTRACT_STR = 'Census Tracts'


def insert_ctract_link():
    for fips in cqry.get_fips():
        ctract_link = f'{BASE_URL}{fips}'
        print(f'{ctract_link=}')
        fld_val = f'[{CTRACT_STR}]({ctract_link})'
        print(f'{fld_val=}')
        dbc.update_fld(cqry.COUNTY_DB, cqry.COUNTY_COLLECT,
                       {FIPS: fips},
                       cflds.CTRACT_LINK, fld_val)


def main():
    insert_ctract_link()


if __name__ == '__main__':
    main()
