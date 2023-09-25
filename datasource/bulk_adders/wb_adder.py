
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os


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
    SOURCE,
    UNITS
)

from common.constants import (  # noqa F401
    START_DATE,
)

from data.domain import (  # noqa F401
    AVERAGE,
    CUMULATIVE,
    INDEX,
    PCNT_CHANGE,
    PERCENT,
    PRICE,
    RANKING,
    RATE,
    RATING,
    RATIO,
    TOTAL,
)

import datasource.ds_adder as dadd

import geo_data.country_query as cqry

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.WBANK

PREV_DONE_COUNTRIES = [
    'AFG',
    'AGO',
    'ALB',
    'ARE',
    'ARG',
    'AUS',
    'AUT',
    'BEL',
    'BGD',
    'BGR',
    'BLR',
    'BOL',
    'BRA',
    'BRB',
    'BWA',
    'CAF',
    'CAN',
    'CHE',
    'CHL',
    'CHN',
    'CIV',
    'CMR',
    'COG',
    'COL',
    'COM',
    'CRI',
    'CUB',
    'CYP',
    'CZE',
    'DEU',
    'DJI',
    'DMA',
    'DNK',
    'DOM',
    'DZA',
    'ECU',
    'EGY',
    'ERI',
    'ESP',
    'EST',
    'ETH',
    'FIN',
    'FRA',
    'GAB',
    'GBR',
    'GHA',
    'GNQ',
    'GRC',
    'GRD',
    'HRV',
    'HTI',
    'HUN',
    'IDN',
    'IND',
    'IRL',
    'IRN',
    'IRQ',
    'ISL',
    'ISR',
    'ITA',
    'JAM',
    'JPN',
    'KEN',
    'KHM',
    'KOR',
    'LAO',
    'LBN',
    'LBR',
    'LBY',
    'LSO',
    'LTU',
    'LUX',
    'LVA',
    'MDG',
    'MDV',
    'MEX',
    'MKD',
    'MLT',
    'MNG',
    'MOZ',
    'MWI',
    'MYS',
    'NGA',
    'NIU',
    'NLD',
    'NOR',
    'NZL',
    'PAK',
    'PER',
    'PHL',
    'POL',
    'PRT',
    'ROU',
    'RUS',
    'RWA',
    'SAU',
    'SDN',
    'SEN',
    'SGP',
    'SLV',
    'SOM',
    'SRB',
    'SVK',
    'SVN',
    'SWE',
    'TCD',
    'THA',
    'TJK',
    'TKL',
    'TLS',
    'TUR',
    'TWN',
    'UGA',
    'UKR',
    'URY',
    'USA',
    'UZB',
    'VEN',
    'VIR',
    'VNM',
    'VUT',
    'WLF',
    'ZAF',
    'ZMB',
    'ZWE',
]

DEPENDENCIES = [
    'ABW',
    'AIA',
    'ALA',
    'AND',
    'ANT',
    'ASM',
    'ATA',
    'ATF',
    'BLM',
    'BMU',
    'BVT',
    'IOT',
    'CYM',
    'COK',
    'CCK',
    'CUW',
    'CXR',
    'ESH',
    'FLK',
    'FRO',
    'GGY',
    'GIB',
    'GLP',
    'GRL',
    'GUF',
    'GUM',
    'HKG',
    'HMD',
    'IMN',
    'JEY',
    'MAC',
    'MAF',
    'MNP',
    'MTQ',
    'MYT',
    'MSR',
    'NCL',
    'NFK',
    'PSE',
    'PCN',
    'PRI',
    'PYF',
    'REU',
    'SHN',
    'SPM',
    'SGS',
    'SJM',
    'SMR',
    'SXM',
    'TCA',
    'UMI',
    'VAT',
    'VGB',
    'VIR',
    'WLF',
]

SPEC_EXCLUDES = [
    'AUS',
    'BGR',
    'CHN',
    'CAN',
    'FIN',
    'FRA',
    'GBR',
    'GHA',
    'HTI',
    'IND',
    'ITA',
    'JAM',
    'MEX',
    'NLD',
    'PHL',
    'NGA',
    'NOR',
    'RUS',
    'SGP',
    'SWE',
    'UKR',
    'USA',
    'AFG',
    'ALB',
    'DZA',
    'AGO',
    'ATG',
    'ARG',
    'ARM'
]

ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    CREATOR: source,
    'indicator': 'SH.DYN.MORT',
    NAME: 'Mortality Rate, Under-5',
    DESCR: """Under-five mortality rate is the probability per 1,000 that a \
newborn baby will die before reaching age five, if subject to age-specific \
mortality rates of the specified year.""",
    CITE: 'World Bank Data Indicators',
    SOURCE: 'The World Bank',
    CAT_CODE: 'HEALT',
    # CAT_CODE2: 'MONET',
    STYPE: '1Y',
    DOMAIN: RATE,
    START_DATE: '1990',
    # 'end_date': '1990',
    UNITS: 'Probability per 1,000 Live Births',
}


def main():
    """
    We may want to exclude just dependencies, or dependencies plus
    countries we've done before.
    """
    countries = cqry.get_choices()
    # exclude_countries = DEPENDENCIES
    exclude_countries = DEPENDENCIES + SPEC_EXCLUDES
    # exclude_countries = DEPENDENCIES + PREV_DONE_COUNTRIES
    for code in countries:
        if code in exclude_countries:
            continue
        this_ds = ds_info.copy()
        this_ds['country'] = code
        this_ds['name'] = f'{countries[code]}: {ds_info["name"]}'
        dsrc = dadd.from_dict(source, this_ds)
        print(f'{dsrc["name"]}')
        print(f'\n********\n{dsrc}\n********\n')
        auth_key = this_ds[PASS_PHRASE]
        del this_ds[PASS_PHRASE]
        ret = 1
        ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
        print(f'{ret=}')
        if ret is None:
            print(f"Stopping due to error adding: {this_ds['name']=}")
            # exit(1)


if __name__ == "__main__":
    main()
