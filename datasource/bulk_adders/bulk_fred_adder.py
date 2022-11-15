
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

from datasource.country import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2
import datasource.data_repos.country_repo as crepo
import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.FRED

country_info = crepo.fetch_countries(fmt=crepo.LIST)

targets = [
    # 'CHN',
    'ARE',  # UAE
    'ARG',
    'AUS',
    'AUT',
    'BEL',
    'BGR',
    # 'BRA',
    # 'CAN',
    # 'CHE',
    'CHL',
    'COL',
    'CRI',
    'CYP',
    'CZE',
    'DNK',
    'DZA',  # Algeria!
    'ESP',
    'EST',
    'FIN',
    'FRA',
    'GAB',
    # 'GBR',
    'GRC',
    # 'IND',
    'IDN',
    'ITA',
    'HRV',
    'HUN',
    'IRL',
    'ISL',
    'ISR',
    # 'JAP',
    # 'KOR',
    'LVA',
    'LTU',
    'LUX',
    'MLT',
    # 'MEX',
    'NLD',
    'NOR',
    'NZL',
    'PER',
    'PHL',
    'POL',
    'PRT',
    'ROU',  # Romania
    'RUS',
    'SAU',
    'SGP',
    'SWE',
    'SVN',
    'SVK',
    'THA',
    'TWN',
    'TUR',
    'UKR',
    # 'USA',
    'ZAF',
]

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'name': '$ Exchange Rate (market+estimated)',
    'descr': 'This is a yearly average of daily rates.',
    'cite': 'St. Louis Federal Reserve Economic Data',
    'cat_code': 'CURRE',
    'stype': '1Y',
    'domain': 'default',
}
SERIES_PRE = 'FXRATE'
SERIES_POST = 'A618NUPN'


def find_country(code3):
    for country in country_info:
        if country[CNTRY_CODE] == code3:
            return country


def main():
    for code3 in targets:
        country = find_country(code3)
        if country:
            this_ds = ds_info.copy()
            this_ds['country'] = code3
            this_ds['name'] = f'{country[CNTRY_NM]}: {ds_info["name"]}'
            this_ds['series_id'] = (SERIES_PRE
                                    + country[CNTRY_CODE2]
                                    + SERIES_POST)
            dsrc = dadd.from_dict(source, this_ds)
            print(dsrc)
            auth_key = this_ds[AUTH_KEY]
            del this_ds[AUTH_KEY]
            ret = dsrc.to_db(pass_phrase=auth_key)
            print(f'{ret=}')


if __name__ == "__main__":
    main()
