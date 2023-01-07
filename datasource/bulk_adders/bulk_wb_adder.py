
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.WBANK

countries = {
    'ALB': 'Albania',
    'AFG': 'Afghanistan',
    'ARG': 'Argentina',
    'AUS': 'Australia',
    'BGD': 'Bangladesh',
    'BRB': 'Barbados',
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
    'HRV': 'Croatia',
    'CUB': 'Cuba',
    'CZE': 'Czechia',
    'ECU': 'Ecuador',
    'EGY': 'Egypt',
    'FIN': 'Finland',
    'FRA': 'France',
    'DEU': 'Germany',
    'GHA': 'Ghana',
    'GRC': 'Greece',
    'HTI': 'Haiti',
    'HUN': 'Hungary',
    'IND': 'India',
    'IDN': 'Indonesia',
    'IRL': 'Ireland',
    'ITA': 'Italy',
    'CIV': 'Ivory Coast',
    'JAM': 'Jamaica',
    'JPN': 'Japan',
    'KEN': 'Kenya',
    'KOR': 'S. Korea',
    'LAO': 'Laos',
    'LBY': 'Libya',
    'MEX': 'Mexico',
    'MNG': 'Mongolia',
    'MOZ': 'Mozambique',
    'NLD': 'Netherlands',
    'NZL': 'New Zealand',
    'NGA': 'Nigeria',
    'NOR': 'Norway',
    'PAK': 'Pakistan',
    'PHL': 'Philippines',
    'NOR': 'Norway',
    'RUS': 'Russia',
    'RWA': 'Rwanda',
    'SAU': 'Saudi Arabia',
    'SGP': 'Singapore',
    'SOM': 'Somalia',
    'ESP': 'Spain',
    'SDN': 'Sudan',
    'SWE': 'Sweden',
    'CHE': 'Switzerland',
    'THA': 'Thailand',
    'TUR': 'Turkey',
    'UGA': 'Uganda',
    'UKR': 'Ukraine',
    'GBR': 'UK',
    'USA': 'US',
    'VNM': 'Vietnam',
    'ZAF': 'South Africa',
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
    'indicator': 'EG.ELC.FOSL.ZS',
    'name': 'Electricity production from oil, gas and coal sources (% of total)',
    'descr': """Sources of electricity refer to the inputs used to \
    generate electricity. Oil \
    refers to crude oil and petroleum products. Gas refers to natural gas but \
    excludes natural gas liquids. Coal \
    refers to all coal and brown coal, both \
    primary (including hard coal and lignite-brown coal) and derived fuels \
    (including patent fuel, coke oven coke, \
    gas coke, coke oven gas, and blast \
     furnace gas). Peat is also included in this category.. """,
    'cite': 'World Bank Data Catalog',
    'cat_code': 'ELECT',
    'stype': '1Y',
    'domain': 'percentage',
    'start_date': '1990',
    'units': 'Percent of total energy usage',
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
        if ret is None:
            print(f"Stopping due to error adding: {this_ds['name']=}")
            exit(1)


if __name__ == "__main__":
    main()
