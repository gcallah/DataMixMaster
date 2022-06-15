
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

from datasource.country import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2
import datasource.country_repo as crepo
import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.FRED

country_info = crepo.fetch_countries(fmt=crepo.LIST)

targets = [
    # 'HUN',
    'ISR',
    'COL',
    'CRI',
    'BEL',
    'AUT',
    'CZE',
    'ISL',
    'LTU',
    'SVN',
    'SVK',
    'LVA',
]

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'series_id': 'IP.PAT.RESD',
    'name': '10-Year Bond Yields',
    'descr': '',
    'cite': 'St. Louis Federal Reserve Economic Data',
    'cat_code': 'SOVER',
    'stype': '1M',
    'domain': 'default',
}


def find_country(code3):
    for country in country_info:
        if country[CNTRY_CODE] == code3:
            return country


def main():
    series_pre = 'IRLTLT01'
    series_post = 'M156N'
    for code3 in targets:
        country = find_country(code3)
        this_ds = ds_info.copy()
        this_ds['country'] = code3
        this_ds['name'] = f'{country[CNTRY_NM]}: {ds_info["name"]}'
        this_ds['series_id'] = (series_pre
                                + country[CNTRY_CODE2]
                                + series_post)
        dsrc = dadd.from_dict(source, this_ds)
        # print(dsrc)
        auth_key = this_ds[AUTH_KEY]
        del this_ds[AUTH_KEY]
        ret = dsrc.to_db(pass_phrase=auth_key)
        print(f'{ret=}')


if __name__ == "__main__":
    main()
