
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

from datasource.data_source import COUNTRY, NAME
from datasource.country import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2
import datasource.data_repos.country_repo as crepo
import datasource.data_repos.state_repo as srepo
import datasource.ds_adder as dadd
from datasource.sources.fred_source import SERIES_ID

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.FRED
STATES = 'states'
COUNTRIES = 'countries'

LOAD_REGION = STATES

country_info = crepo.fetch_countries(fmt=crepo.LIST)
state_info = srepo.fetch_states()

countries = [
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
    NAME: 'Job Postings on Indeed',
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
    'cite': 'Indeed: Job Postings on Indeed, retrieved from FRED',
    'units': 'Index Feb, 1 2020=100, Not Seasonally Adjusted',
    'cat_code': 'LABUS',
    'stype': '1D',
    'domain': 'index',
}
SERIES_PRE = 'IHLIDXUS'
SERIES_POST = ''


def find_country(code3):
    for country in country_info:
        if country[CNTRY_CODE] == code3:
            return country


def add_to_db(dsrc_info):
    dsrc = dadd.from_dict(source, dsrc_info)
    print(dsrc)
    auth_key = dsrc_info[PASS_PHRASE]
    del dsrc_info[PASS_PHRASE]
    ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
    if not ret:
        print(f'Exiting due to error in {dsrc_info=}')
    print(f'{ret=}')


def main():
    if LOAD_REGION == COUNTRIES:
        for code3 in countries:
            country = find_country(code3)
            if country:
                this_ds = ds_info.copy()
                this_ds[COUNTRY] = code3
                this_ds[NAME] = f'{country[CNTRY_NM]}: {ds_info[NAME]}'
                this_ds[SERIES_ID] = (SERIES_PRE
                                      + country[CNTRY_CODE2]
                                      + SERIES_POST)
                add_to_db(this_ds)
    elif LOAD_REGION == STATES:
        print(f'{LOAD_REGION =}')
        for abbrev in state_info:
            this_ds = ds_info.copy()
            this_ds['state'] = abbrev
            state_nm = state_info[abbrev]
            this_ds[NAME] = f'{state_nm}: {ds_info[NAME]}'
            this_ds[SERIES_ID] = (SERIES_PRE + abbrev)
            print(f'{this_ds=}')
            add_to_db(this_ds)


if __name__ == "__main__":
    main()
