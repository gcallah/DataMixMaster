
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

from datasource.country import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2
import datasource.data_repos.country_repo as crepo
import datasource.ds_adder as dadd

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.FRED

country_info = crepo.fetch_countries(fmt=crepo.LIST)

targets = [
    # 'CHN',
    # 'ARE',  # UAE
    # 'ARG',
    'AUS',
    # 'AUT',
    # 'BEL',
    # 'BGR',
    # # 'BRA',
    'CAN',
    # # 'CHE',
    # 'CHL',
    # 'COL',
    # 'CRI',
    # 'CYP',
    # 'CZE',
    'DEU',
    # 'DNK',
    # 'DZA',  # Algeria!
    # 'ESP',
    # 'EST',
    # 'FIN',
    'FRA',
    # 'GAB',
    'GBR',
    # 'GRC',
    # # 'IND',
    # 'IDN',
    # 'ITA',
    # 'HRV',
    # 'HUN',
    'IRL',
    # 'ISL',
    # 'ISR',
    # # 'JAP',
    # # 'KOR',
    # 'LVA',
    # 'LTU',
    # 'LUX',
    # 'MLT',
    # # 'MEX',
    # 'NLD',
    # 'NOR',
    # 'NZL',
    # 'PER',
    # 'PHL',
    # 'POL',
    # 'PRT',
    # 'ROU',  # Romania
    # 'RUS',
    # 'SAU',
    # 'SGP',
    # 'SWE',
    # 'SVN',
    # 'SVK',
    # 'THA',
    # 'TWN',
    # 'TUR',
    # 'UKR',
    # # 'USA',
    # 'ZAF',
]

ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'name': 'New Job Postings',
    'descr': """Indeed calculates the index change \
in seasonally-adjusted job postings \
since February 1, 2020, the pre-pandemic baseline. Indeed seasonally \
adjusts each series based on historical patterns in 2017, 2018, and 2019. \
Each series, including the national trend, occupational sectors, and \
sub-national geographies, is seasonally adjusted separately. Indeed \
switched to this new methodology in December 2022 and now reports all \
historical data using this new methodology. Historical numbers have been \
revised and may differ significantly from originally reported values. The \
new methodology applies a detrended seasonal adjustment factor to the index \
change in job postings. For more information, see Frequently Asked \
Questions regarding Indeed Data.
""",
    'cite': 'Indeed: New Job Postings on Indeed, retrieved from FRED',
    'units': 'Index Feb, 1 2020=100, Not Seasonally Adjusted',
    'cat_code': 'LABOR',
    'stype': '1D',
    'domain': 'index',
}
SERIES_PRE = 'IHLIDXNEWNSA'
SERIES_POST = ''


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
            # print(dsrc)
            auth_key = this_ds[PASS_PHRASE]
            del this_ds[PASS_PHRASE]
            ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
            if not ret:
                print(f'Exiting due to error on: {country[CNTRY_NM]}')
            print(f'{ret=}')


if __name__ == "__main__":
    main()
