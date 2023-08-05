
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

from common.constants import (  # noqa F401
    START_DATE,
)

from data.domain import (  # noqa F401
    AVERAGE,
    CUMULATIVE,
    PERCENT,
    PRICE,
    RATE,
    TOTAL,
)
from data.freq import (  # noqa F401
    ANNUALLY,
    MONTHLY,
    QUARTERLY,
    WEEKLY,
)

import geo_data.country_query as cqry
import geo_data.state_query as sqry

import datasource.ds_adder as dadd
from datasource.sources.fred_source import SERIES_ID

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.FRED
STATES = 'states'
COUNTRIES = 'countries'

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

# this set will differ for each data series
EXCLUDE_STATES = [
    'AL',
    'LA',
    'MS',
    'SC',
    'TN',
]

ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    CREATOR: source,
    NAME: "Bachelor's Degree or Higher",
    DESCR: """Estimate of educational attainment  \
for population 18 years old \
and over whose highest degree was a bachelor's, master's, or professional \
or doctorate degree (ACS variable S1501_C02_015E from table S1501). \
 \
For more information about the subject definitions, see the ACS technical \
documentation. \
 \
Data for 2020 are based on the experimental  \
estimates from the 1-year American \
Community Survey released by the Census Bureau instead of the traditional \
1-year estimates. For more information, visit the 2020 ACS 1-Year \
Experimental Data Release page. \
 \
Single-year estimates from the American Community Survey (ACS) are "period" \
estimates derived from a data sample collected over a period of time, as \
opposed to "point-in-time" estimates such as those from past decennial \
censuses. ACS single-year estimates include data collected over a 12-month \
period; explicitly the calendar year (e.g., the 2015 ACS covers the period \
from January 2015 through December 2015). \
 \
Please see the ACS handbook (Section 3, "Understanding and Using ACS \
Single-Year and Multiyear Estimates" p. 13) for a comprehensive set of \
details and clarifications.""",
    CITE: 'U.S. Census Bureau, retrieved from FRED',
    UNITS: 'Percent, Not Seasonally Adjusted',
    CAT_CODE: 'EDUCA',
    # CAT_CODE2: 'LABUS',
    STYPE: ANNUALLY,
    DOMAIN: PERCENT,
    START_DATE: '2006',
}
# FRED series typically have some code either before or after the geo code;
# but generally not both. So one of these will often be blank.
# There are exceptions!
SERIES_PRE = 'GCT1502'
SERIES_POST = ''


def find_country(countries, code3):
    for country in countries:
        if country == code3:
            return countries[country]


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
        country = find_country(countries, code3)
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


def add_states(states, by_fips=False):
    for code in states:
        if code in EXCLUDE_STATES:
            continue
        this_ds = ds_info.copy()
        state_nm = states[code]
        this_ds[NAME] = f'{state_nm}: {ds_info[NAME]}'
        this_ds[COUNTRY] = 'USA'
        if by_fips:
            this_ds[STATE_CODE] = sqry.get_state_code_by_fips(code)
        else:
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
    by_fips = False
    if len(sys.argv) > 2:
        by_fips = sys.argv[2]
    if load_region == COUNTRIES:
        add_countries(cqry.get_choices())
    elif load_region == STATES:
        if by_fips:
            state_info = sqry.get_choices_by_fips()
        else:
            state_info = sqry.get_choices()
        add_states(state_info, by_fips=by_fips)
    else:
        print(USAGE)
        exit(1)
    exit(0)


if __name__ == "__main__":
    main()
