"""
Read country populations and areas per state into our DB.
"""
import backendcore.data.db_connect as dbc

from backendcore.data.fields import (
    MORE_INFO,
)

from geo_data.consts import MORE_INFO_URL

from geo_data.country_query import (
    CNTRY_CODE,
    CNTRY_COLLECT,
    CNTRY_DB,
    CNTRY_NM,
    get_choices,
)

USAGE = 'country_more.py'
BASE_URL = f'{MORE_INFO_URL}/country'
SAMPLE_URL = f'{BASE_URL}/IND'
MORE_INFO_VAL = 'More Info'


def insert_more_info(countries):
    for code in countries:
        country_nm = countries[code]
        more_info_url = f'{BASE_URL}/{code}'
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        dbc.update_fld(CNTRY_DB, CNTRY_COLLECT,
                       {CNTRY_CODE: code},
                       MORE_INFO, more_info_val)


def main():
    print('Running country more info load')
    countries = get_choices()
    print(f'{countries=}')
    insert_more_info(countries)


if __name__ == '__main__':
    main()
