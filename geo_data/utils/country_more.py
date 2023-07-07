"""
Read country populations and areas per state into our DB.
"""
import data.db_connect as dbc

from common.fields import (
    MORE_INFO,
)

from geo_data.country_query import (
    CNTRY_COLLECT,
    CNTRY_DB,
    CNTRY_NM,
    get_choices,
)

USAGE = 'country_more.py'
BASE_URL = 'https://en.wikipedia.org/wiki'
SAMPLE_URL = f'{BASE_URL}/Italy'
COMMA = '%2C'
MORE_INFO_VAL = 'More Info'


def fix_country_nm(country_nm):
    return country_nm.replace(' ', '_')


def insert_more_info(countries):
    for code in countries:
        country_nm = countries[code]
        country_nm = fix_country_nm(country_nm)
        if not country_nm:
            continue
        print(f'{country_nm=}')
        url_suffix = f'{country_nm}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        dbc.update_fld(CNTRY_DB, CNTRY_COLLECT,
                       {'three_char_code': code},
                       MORE_INFO, more_info_val)


def main():
    print('Running country more info load')
    countries = get_choices()
    print(f'{countries=}')
    insert_more_info(countries)


if __name__ == '__main__':
    main()
