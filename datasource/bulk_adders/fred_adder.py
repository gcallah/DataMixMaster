
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os
import sys

from common.api_consts import (  # noqa F401
    CAT_CODE,
    CAT_CODE2,
    CITE,
    CNTRY_NM,
    CNTRY_CODE2,
    COUNTRY,
    CREATOR,
    DESCR,
    DOMAIN,
    NAME,
    STATE_CODE,
    STYPE,
    UNITS
)

from data.domain import (  # noqa F401
    AVERAGE,
    CUMULATIVE,
    PERCENT,
    RATE,
    TOTAL,
)
from data.freq import (  # noqa F401
    ANNUALLY,
    MONTHLY,
    QUARTERLY,
)

import geo_data.country_query as cqry
import geo_data.state_query as sqry

import datasource.ds_adder as dadd
from datasource.sources.fred_source import SERIES_ID

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.FRED
STATES = 'states'
COUNTRIES = 'countries'

country_info = cqry.get_choices()
state_info = sqry.get_choices()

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
    # 'IRL',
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
    'USA',
    # 'ZAF',
]

ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    CREATOR: source,
    NAME: 'Resident Population',
    DESCR: 'Data for "Resident Population" from 1900 to present are estimates '
           + 'as of July 1',
    CITE: 'U.S. Census Bureau, Resident Population, retrieved from FRED',
    UNITS: 'Thousands of Persons, Not Seasonally Adjusted',
    CAT_CODE: 'DEMOG',
    # CAT_CODE2: 'MACRO',
    STYPE: ANNUALLY,
    DOMAIN: CUMULATIVE,
}
# FRED series typically have some code either before or after the geo code;
# but generally not both. So one of these will often be blank.
SERIES_PRE = ''
SERIES_POST = 'POP'


def find_country(code3):
    for country in country_info:
        if country == code3:
            return country_info[country]


def add_to_db(dsrc_info):
    dsrc = dadd.from_dict(source, dsrc_info)
    # print(dsrc)
    auth_key = dsrc_info[PASS_PHRASE]
    del dsrc_info[PASS_PHRASE]
    ret = None
    ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
    if not ret:
        print(f'Exiting due to error in {dsrc_info=}')
    print(f'{ret=}')


def add_countries(countries: dict):
    for code3 in countries:
        country = find_country(code3)
        if country:
            this_ds = ds_info.copy()
            # if we're dealing with employment data:
            # if code3 == 'USA':
            #    this_ds[CAT_CODE2] = 'LABUS'
            this_ds[COUNTRY] = code3
            this_ds[NAME] = f'{country[CNTRY_NM]}: {ds_info[NAME]}'
            this_ds[SERIES_ID] = (SERIES_PRE
                                  + country[CNTRY_CODE2]
                                  + SERIES_POST)
            # print(f'{this_ds=}')
            add_to_db(this_ds)


def add_states(states):
    for code in states:
        this_ds = ds_info.copy()
        state_nm = states[code]
        this_ds[NAME] = f'{state_nm}: {ds_info[NAME]}'
        this_ds[COUNTRY] = 'USA'
        this_ds[STATE_CODE] = code
        this_ds[SERIES_ID] = (SERIES_PRE + code + SERIES_POST)
        print(f'{this_ds=}')
        add_to_db(this_ds)


USAGE = f'USAGE: fred_adder.py [{STATES} | {COUNTRIES}]'


def main():
    if len(sys.argv) < 2:
        print(USAGE)
        exit(1)
    load_region = sys.argv[1]
    if load_region == COUNTRIES:
        add_countries(countries)
    elif load_region == STATES:
        add_states(state_info)
    else:
        print(USAGE)
        exit(1)
    exit(0)


if __name__ == "__main__":
    main()
