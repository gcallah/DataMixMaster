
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

from datasource.sources.wbank_source import INDICATOR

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
    'NIU',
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
    'TKL',
    'TWN',
    'UMI',
    'VAT',
    'VGB',
    'VIR',
    'WLF',
]

SPEC_EXCLUDES = [
    'BRA',
    'CHN',
    'CAN',
    'ITA',
    'MEX',
    'PHL',
    'RUS',
    'ESP',
    'SWE',
    'UGA',
    'USA',
]

ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    CREATOR: source,
    INDICATOR: 'SH.STA.OWAD.ZS',
    NAME: 'Prevalence of Overweight Adults',
    DESCR: """
""",
    CITE: 'World Bank Data Indicators',
    SOURCE: 'The World Bank',
    CAT_CODE: 'HEALT',
    # CAT_CODE2: 'CLIMA',
    STYPE: '1Y',
    DOMAIN: PERCENT,
    START_DATE: '1990',
    'end_date': '2016',
    UNITS: 'Percentage of Adults',
}


def main():
    """
    We may want to exclude just dependencies, or dependencies plus
    countries we've done before.
    Or we may even want to include just the PREV_DONE_COUNTRIES when the
    World Bank has spotty data.
    """
    countries = cqry.get_choices()
    # exclude_countries = DEPENDENCIES
    exclude_countries = DEPENDENCIES + SPEC_EXCLUDES
    # exclude_countries = DEPENDENCIES + PREV_DONE_COUNTRIES
    # for code in countries:
    for code in PREV_DONE_COUNTRIES:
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
        # ret = 1
        ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
        print(f'{ret=}')
        if ret is None:
            print(f"Stopping due to error adding: {this_ds['name']=}")
            exit(1)


if __name__ == "__main__":
    main()
