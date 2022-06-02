
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.WBANK

countries = {
    'AUS': 'Australia',
    'BGR': 'Bulgaria',
    'CHN': 'China',
    'CAN': 'Canada',
    'FIN': 'Finland',
    'FRA': 'France',
    'GBR': 'UK',
    'GHA': 'Ghana',
    'HTI': 'Haiti',
    'IND': 'India',
    'ITA': 'Italy',
    'JAM': 'Jamaica',
    'MEX': 'Mexico',
    'NLD': 'Netherlands',
    'PHL': 'Philippines',
    'NGA': 'Nigeria',
    'NOR': 'Norway',
    'RUS': 'Russia',
    'SGP': 'Singapore',
    'SWE': 'Sweden',
    'UKR': 'Ukraine',
    'USA': 'US',
}

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'indicator': 'SH.DYN.MORT',
    'name': 'Mortality Rate, Under-5 (Per 1,000 Live Births)',
    'descr': "Under-five mortality rate is the probability per 1,000 that a "
             + "newborn baby will die before reaching age five, "
             + "if subject to age-specific "
             + "mortality rates of the specified year.",
    'cite': 'World Bank ESG Dataset',
    'cat_code': 'HEALT',
    'stype': '1Y',
    'domain': 'default',
}


def main():
    for code in countries:
        this_ds = ds_info.copy()
        this_ds['country'] = code
        this_ds['name'] = f'{countries[code]}: {ds_info["name"]}'
        dsrc = dadd.from_dict(source, this_ds)
        print(dsrc)
        auth_key = this_ds[AUTH_KEY]
        del this_ds[AUTH_KEY]
        ret = dsrc.to_db(pass_phrase=auth_key)
        print(f'{ret=}')


if __name__ == "__main__":
    main()
