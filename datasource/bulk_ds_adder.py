
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.WBANK

countries = {
    'AFG': 'Afghanistan',
    'ARG': 'Argentina',
    'AUS': 'Australia',
    'BGD': 'Bangladesh',
    'BOL': 'Bolivia',
    'BRA': 'Brazil',
    'BGR': 'Bulgaria',
    'KHM': 'Cambodia',
    'CAN': 'Canada',
    'CHL': 'Chile',
    'CHN': 'China',
    'COL': 'Columbia',
    'COG': 'Rep. of the Congo',
    'CRI': 'Costa Rica',
    'CUB': 'Cuba',
    'CZE': 'Czechia',
    'EGY': 'Egypt',
    'FIN': 'Finland',
    'FRA': 'France',
    'GER': 'Germany',
    'GHA': 'Ghana',
    'GRC': 'Greece',
    'HTI': 'Haiti',
    'HUN': 'Hungary',
    'IND': 'India',
    'IDN': 'Indonesia',
    'ITA': 'Italy',
    'CIV': 'Ivory Coast',
    'JAM': 'Jamaica',
    'JPN': 'Japan',
    'KEN': 'Kenya',
    'KOR': 'S. Korea',
    'LAO': 'Laos',
    'MEX': 'Mexico',
    'NLD': 'Netherlands',
    'NGA': 'Nigeria',
    'NOR': 'Norway',
    'PHL': 'Philippines',
    'NOR': 'Norway',
    'RUS': 'Russia',
    'RWA': 'Rwanda',
    'SAU': 'Saudi Arabia',
    'SGP': 'Singapore',
    'SOM': 'Somalia',
    'SWE': 'Sweden',
    'CHE': 'Switzerland',
    'THA': 'Thailand',
    'TUR': 'Turkey',
    'UGA': 'Uganda',
    'UKR': 'Ukraine',
    'GBR': 'UK',
    'USA': 'US',
    'VNM': 'Vietnam',
    'ZMB': 'Zambia',
}

"""
Africa:
    'EGY': 'Egypt',
    'GHA': 'Ghana',
    'CIV': 'Ivory Coast',
    'KEN': 'Kenya',
    'NGA': 'Nigeria',
    'UGA': 'Uganda',
"""

first = {
    'AUS': 'Australia',
    'CAN': 'Canada',
    'FIN': 'Finland',
    'GER': 'Germany',
    'JPN': 'Japan',
    'NOR': 'Norway',
    'SGP': 'Singapore',
    'GBR': 'UK',
}

developing = {
    'AFG': 'Afghanistan',
    'BWA': 'Botswana',
    'BGR': 'Bulgaria',
    'KHM': 'Cambodia',
    'COL': 'Columbia',
    'CUB': 'Cuba',
    'EGY': 'Egypt',
    'GHA': 'Ghana',
    'HTI': 'Haiti',
    'CIV': 'Ivory Coast',
    'JAM': 'Jamaica',
    'KEN': 'Kenya',
    'MEX': 'Mexico',
    'NGA': 'Nigeria',
    'PAK': 'Pakistan',
    'RWA': 'Rwanda',
    'SOM': 'Somalia',
    'ZAF': 'South Africa',
    'TUR': 'Turkey',
    'VNM': 'Vietnam',
    'ZMB': 'Zambia',
}

"""
    'BRA': 'Brazil',
    'IND': 'India',
    'IDN': 'Indonesia',
    'PHL': 'Philippines',
    'UGA': 'Uganda',
"""

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'indicator': 'GC.XPN.COMP.ZS',
    'name': 'Compensation of Employees (% of Expense)',
    'descr': 'Compensation of employees consists of all '
             + 'payments in cash, as well as in kind '
             + '(such as food and housing), to employees '
             + 'in return for services rendered, and '
             + 'government contributions to social insurance '
             + 'schemes such as social security and '
             + 'pensions that provide benefits to employees.',
    'cite': 'World Bank World Development Indicators',
    'cat_code': 'LABOR',
    'stype': '1Y',
    'domain': 'default',
}


def main():
    ctry_list = countries
    for code in ctry_list:
        this_ds = ds_info.copy()
        this_ds['country'] = code
        this_ds['name'] = f'{ctry_list[code]}: {ds_info["name"]}'
        dsrc = dadd.from_dict(source, this_ds)
        print(dsrc)
        auth_key = this_ds[AUTH_KEY]
        del this_ds[AUTH_KEY]
        ret = dsrc.to_db(pass_phrase=auth_key)
        print(f'{ret=}')


if __name__ == "__main__":
    main()
