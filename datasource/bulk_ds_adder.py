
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
    'AUS': 'Australia',
    'BRA': 'Brazil',
    'BGR': 'Bulgaria',
    'KHM': 'Cambodia',
    'CAN': 'Canada',
    'CHN': 'China',
    'COL': 'Columbia',
    'CUB': 'Cuba',
    'FIN': 'Finland',
    'FRA': 'France',
    'GER': 'Germany',
    'HTI': 'Haiti',
    'IND': 'India',
    'IDN': 'Indonesia',
    'ITA': 'Italy',
    'JAM': 'Jamaica',
    'JPN': 'Japan',
    'MEX': 'Mexico',
    'NLD': 'Netherlands',
    'NOR': 'Norway',
    'PHL': 'Philippines',
    'NOR': 'Norway',
    'RUS': 'Russia',
    'RWA': 'Rwanda',
    'SGP': 'Singapore',
    'SOM': 'Somalia',
    'SWE': 'Sweden',
    'TUR': 'Turkey',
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
    'indicator': 'GE.EST',
    'name': '',
    'descr': "Hospital beds include inpatient beds available in public, private, general, and specialized hospitals and rehabilitation centers. In most cases beds for both acute and chronic care are included.
    'cite': 'World Bank ESG Dataset',
    'cat_code': 'HEALT',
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
