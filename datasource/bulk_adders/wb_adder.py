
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

exclude_countries = [
    'ABW',
    'AFG',
    'AGO',
    'ALA',
    'ALB',
    'AND',
    'ANT',
    'ARE',
    'ARG',
    'ASM',
    'ATA',
    'ATF',
    'AUS',
    'AUT',
    'BEL',
    'BGD',
    'BGR',
    'BLM',
    'BLR',
    'BOL',
    'BRA',
    'BRB',
    'BVT',
    'BWA',
    'CAF',
    'CAN',
    'CHE',
    'CHL',
    'CHN',
    'CIV',
    'CCK',
    'CMR',
    'COG',
    'COL',
    'COK',
    'COM',
    'CRI',
    'CUB',
    'CXR',
    'CYM',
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
    'ESH',
    'ESP',
    'EST',
    'ETH',
    'FIN',
    'FLK',
    'FRA',
    'FRO',
    'GAB',
    'GBR',
    'GGY',
    'GHA',
    'GIB',
    'GNQ',
    'GRC',
    'GRD',
    'GRL',
    'GUF',
    'GUM',
    'HKG',
    'HMD',
    'HRV',
    'HTI',
    'HUN',
    'IDN',
    'IMN',
    'IND',
    'IOT',
    'IRL',
    'IRN',
    'IRQ',
    'ISL',
    'ISR',
    'ITA',
    'JAM',
    'JEY',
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
    'MAC',
    'MAF',
    'MDG',
    'MDV',
    'MEX',
    'MKD',
    'MLT',
    'MNG',
    'MNP',
    'MOZ',
    'MSR',
    'MTQ',
    'MWI',
    'MYS',
    'MYT',
    'NCL',
    'NGA',
    'NIU',
    'NFK',
    'NLD',
    'NOR',
    'NZL',
    'PAK',
    'PCN',
    'PER',
    'PHL',
    'POL',
    'PRI',
    'PRT',
    'PSE',
    'PYF',
    'REU',
    'ROU',
    'RUS',
    'RWA',
    'SAU',
    'SDN',
    'SEN',
    'SGP',
    'SGS',
    'SHN',
    'SJM',
    'SLV',
    'SOM',
    'SPM',
    'SRB',
    'SVK',
    'SVN',
    'SWE',
    'TCA',
    'TCD',
    'THA',
    'TJK',
    'TKL',
    'TLS',
    'TUR',
    'TWN',
    'UGA',
    'UKR',
    'UMI',
    'URY',
    'USA',
    'UZB',
    'VEN',
    'VGB',
    'VIR',
    'VNM',
    'VAT',
    'VUT',
    'WLF',
    'ZAF',
    'ZMB',
    'ZWE',
]


ds_info = {
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    CREATOR: source,
    'indicator': 'VA.EST',
    NAME: 'Voice and Accountability: Estimate',
    DESCR: """Voice and Accountability captures perceptions of the extent to
which a country's citizens are able to participate in selecting their
government, as well as freedom of expression, freedom of association, and a
free media. Estimate gives the country's score on the aggregate indicator,
in units of a standard normal distribution, i.e. ranging from approximately
-2.5 to 2.5.
""",
    CITE: 'World Bank Data Catalog',
    SOURCE: 'The World Bank',
    CAT_CODE: 'GOVER',
    CAT_CODE2: 'SOCIA',
    STYPE: '1Y',
    DOMAIN: RATING,
    'start_date': '2000',
    UNITS: 'Standard normal distribution from -2.5 to 2.5',
}


def main():
    countries = cqry.get_choices()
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
            exit(1)


if __name__ == "__main__":
    main()
