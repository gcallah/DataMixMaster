"""
Read county populations and areas per state into our DB.
"""
import backendcore.data.db_connect as dbc

from backendcore.data.fields import ORIGIN

import geo_data.state_query as sqry

USAGE = 'state_county_link.py'
BASE_URL = '$ORIGIN/misc/US_Counties/results?state='
COUNTY_FLD = 'county_link'
COUNTY_STR = 'Counties'


def insert_county_link():
    for state in sqry.fetch_state_codes():
        county_link = f'{BASE_URL}{state}'
        print(f'{county_link=}')
        fld_val = f'[{COUNTY_STR}]({county_link})'
        print(f'{fld_val=}')
        dbc.update_fld(sqry.STATE_DB, sqry.STATE_COLLECT,
                       {'code': state},
                       COUNTY_FLD, fld_val)


def main():
    insert_county_link()


if __name__ == '__main__':
    main()
