"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

from datasource.country import CNTRY_CODE, CNTRY_NM, CNTRY_CODE2
import datasource.country_repo as crepo
import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

SOURCE = dadd.FRED

STATES = {
#    "AL": "Alabama",
    "AK": "Alaska",
    "AZ": "Arizona",
    "AR": "Arkansas",
    "CA": "California",
    "CO": "Colorado",
    "CT": "Connecticut",
    "DE": "Delaware",
    "DC": "Washington D.C.",
    "FL": "Florida",
    "GA": "Georgia",
    "HI": "Hawaii",
    "ID": "Idaho",
    "IL": "Illinois",
    "IN": "Indiana",
    "IA": "Iowa",
    "KS": "Kansas",
    "KY": "Kentucky",
    "LA": "Louisiana",
    "ME": "Maine",
    "MD": "Maryland",
    "MA": "Massachusetts",
    "MI": "Michigan",
    "MN": "Minnesota",
    "MS": "Mississippi",
    "MO": "Missouri",
    "MT": "Montana",
    "NE": "Nebraska",
    "NV": "Nevada",
    "NH": "New Hampshire",
    "NJ": "New Jersey",
    "NM": "New Mexico",
    "NY": "New York",
    "NC": "North Carolina",
    "ND": "North Dakota",
    "OH": "Ohio",
    "OK": "Oklahoma",
    "OR": "Oregon",
    "PA": "Pennsylvania",
    "RI": "Rhode Island",
    "SC": "South Carolina",
    "SD": "South Dakota",
    "TN": "Tennessee",
    #"TX": "Texas",
    "UT": "Utah",
    "VT": "Vermont",
    "VA": "Virginia",
    "WA": "Washington",
    "WV": "West Virginia",
    "WI": "Wisconsin",
    "WY": "Wyoming",
}

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': SOURCE,
    'name': 'Initial Unemployment Claims',
    'descr': 'An initial claim is a claim filed by an unemployed individual after a separation from an employer. The claim requests a determination of basic eligibility for the Unemployment Insurance program.',
    'cite': 'St. Louis Federal Reserve Economic Data',
    'cat_code': 'LABOR',
    'stype': '7D',
    'domain': 'total',
}

SERIES_POST = 'ICLAIMS'


def main():
    for code, full_state in STATES.items():
        this_ds = ds_info.copy()
        this_ds['country'] = 'USA'
        this_ds['name'] = f'{full_state}: {ds_info["name"]}'
        this_ds['series_id'] = f'{code}{SERIES_POST}'
        dsrc = dadd.from_dict(SOURCE, this_ds)
        print(dsrc)
        auth_key = this_ds[AUTH_KEY]
        del this_ds[AUTH_KEY]
        ret = dsrc.to_db(pass_phrase=auth_key)
        print(f'{ret=}')


if __name__ == "__main__":
    main()
