
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os

import datasource.ds_adder as dadd

PASS_PHRASE = dadd.PASS_PHRASE

source = dadd.WBANK

countries = {
    "ALB": "Albania",
    "AFG": "Afghanistan",
    "AGO": "Angola",
    "ARG": "Argentina",
    "AUS": "Australia",
    "AUT": "Austria",
    "BGD": "Bangladesh",
    "BRB": "Barbados",
    "BLR": "Belarus",
    "BEL": "Belgium",
    "BOL": "Bolivia",
    "BWA": "Botswana",
    "BRA": "Brazil",
    "BGR": "Bulgaria",
    "KHM": "Cambodia",
    "CMR": "Cameroon",
    "CAN": "Canada",
    "CAF": "Central African Republic",
    "TCD": "Chad",
    "CHL": "Chile",
    "CHN": "China",
    "COL": "Columbia",
    "COG": "Rep. of the Congo",
    "CRI": "Costa Rica",
    "HRV": "Croatia",
    "CUB": "Cuba",
    "CZE": "Czechia",
    "DNK": "Denmark",
    "DJI": "Djibouti",
    "DMA": "Dominica",
    "DOM": "Dominican Republic",
    "ECU": "Ecuador",
    "EGY": "Egypt",
    "SLV": "El Salvador",
    "GNQ": "Equatorial Guinea",
    "ERI": "Eritrea",
    "EST": "Estonia",
    "ETH": "Ethiopia",
    "FIN": "Finland",
    "FRA": "France",
    "DEU": "Germany",
    "GHA": "Ghana",
    "GRC": "Greece",
    "HTI": "Haiti",
    "HUN": "Hungary",
    "IND": "India",
    "IDN": "Indonesia",
    "IRN": "Iran",
    "IRQ": "Iraq",
    "IRL": "Ireland",
    "ISR": "Israel",
    "ITA": "Italy",
    "CIV": "Ivory Coast",
    "JAM": "Jamaica",
    "JPN": "Japan",
    "KEN": "Kenya",
    "KOR": "S. Korea",
    "LAO": "Laos",
    "LVA": "Latvia",
    "LBN": "Lebanon",
    "LSO": "Lesotho",
    "LBR": "Liberia",
    "LBY": "Libya",
    "MKD": "Macedonia",
    "MDG": "Madagascar",
    "MWI": "Malawi",
    "MYS": "Malaysia",
    "MEX": "Mexico",
    "MNG": "Mongolia",
    "MOZ": "Mozambique",
    "NLD": "Netherlands",
    "NZL": "New Zealand",
    "NGA": "Nigeria",
    "NOR": "Norway",
    "PAK": "Pakistan",
    "PHL": "Philippines",
    "POL": "Poland",
    "PRT": "Portugal",
    "NOR": "Norway",
    "RUS": "Russia",
    "RWA": "Rwanda",
    "SAU": "Saudi Arabia",
    "SEN": "Senegal",
    "SRB": "Serbia",
    "SGP": "Singapore",
    "SOM": "Somalia",
    "ESP": "Spain",
    "SDN": "Sudan",
    "SWE": "Sweden",
    "CHE": "Switzerland",
    "TWN": "Taiwan",
    "TJK": "Tajikistan",
    "THA": "Thailand",
    "TUR": "Turkey",
    "UGA": "Uganda",
    "UKR": "Ukraine",
    "GBR": "UK",
    "USA": "US",
    "URY": "Uruguay",
    "UZB": "Uzbekistan",
    "VUT": "Vanuatu",
    "VEN": "Venezuela",
    "VNM": "Vietnam",
    "ZAF": "South Africa",
    "ZMB": "Zambia",
    "ZWE": "Zimbabwe",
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

# sort of list of 1st world... really just another list to add
first = {
    # AUS': 'Australia',
    # BRA': 'Brazil',
    # CAN': 'Canada',
    # FIN': 'Finland',
    'DEU': 'Germany',
    'IDN': 'Indonesia',
    'IRL': 'Ireland',
    'ITA': 'Italy',
    'JPN': 'Japan',
    'MEX': 'Mexico',
    'NLD': 'Netherlands',
    'NZL': 'New Zealand',
    'NOR': 'Norway',
    'PHL': 'Philippines',
    'RUS': 'Russia',
    'SGP': 'Singapore',
    'ZAF': 'South Africa',
    'SWE': 'Sweden',
    'CHE': 'Switzerland',
    'TUR': 'Turkey',
    'GBR': 'UK',
    'USA': 'US',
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
    PASS_PHRASE: os.environ['DS_ADDER_KEY'],
    'creator': source,
    'indicator': 'IC.BUS.EASE.XQ',
    'name': 'Percent of Children Employed',
    'descr': """Ease of doing business ranks economies \
from 1 to 190, with first place \
being the best. A high ranking (a low numerical rank) means that the \
regulatory environment is conducive to business operation. The index \
averages the country's percentile rankings on 10 topics covered in the \
World Bank's Doing Business. The ranking on each topic is the simple \
average of the percentile rankings on its component indicators.
    """,
    'cite': 'World Bank ESG Data',
    'source': 'The World Bank',
    'cat_code': 'GOVER',
    'cat_code2': 'SOCIA',
    'stype': '1Y',
    'domain': 'percent',
    'start_date': '1972',
    'units': 'Percent of Children Aged 7-14',
}


def main():
    ctry_list = countries
    for code in ctry_list:
        this_ds = ds_info.copy()
        this_ds['country'] = code
        this_ds['name'] = f'{ctry_list[code]}: {ds_info["name"]}'
        dsrc = dadd.from_dict(source, this_ds)
        # print(dsrc)
        auth_key = this_ds[PASS_PHRASE]
        del this_ds[PASS_PHRASE]
        ret = dsrc.to_db(pass_phrase=auth_key, user='gcallah@mac.com')
        print(f'{ret=}')
        if ret is None:
            print(f"Stopping due to error adding: {this_ds['name']=}")
            exit(1)


if __name__ == "__main__":
    main()
