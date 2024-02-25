
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import json

import backendcore.data.db_connect as dbc

import datasource.data_repos.state_repo as srepo
import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.FRED

# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)

state_info = srepo.fetch_states()

cols = {
    'state': {'rename': 'State'},
    'tot_cases': {'rename': 'Total Cases',
                  'units': 'Total cases to date',
                  'domain': 'cumulative'},
    'new_case': {'rename': 'New Cases',
                 'units': 'New cases in this period',
                 'domain': 'total'},
    'pnew_case': {'rename': 'New Probable Cases',
                  'units': 'New probablr cases in this period',
                  'domain': 'total'},
    'tot_death': {'rename': 'Total Deaths',
                  'units': 'Total deaths to date',
                  'domain': 'cumulative'},
    'new_death': {'rename': 'New Deaths',
                  'units': 'New deaths in this period',
                  'domain': 'total'},
    'pnew_death': {'rename': 'New Probable Deaths',
                   'units': 'New probable deaths in this period',
                   'domain': 'total'},
    'created_at': {'drop': 'true'},
    'consent_cases': {'drop': 'true'},
    'consent_deaths': {'drop': 'true'}
}

ds_info = {
    'active': 'true',
    'name': 'COVID-19 Cases and Deaths',
    'descr': 'The Center for Disease Control tracks these numbers per state.',
    'cite': 'Center for Disease Control',
    'cat_code': 'HEALT',
    'dtype': 'time series',
    'stype': '1D',
    'col_hdr_path': [],
    'col_hdr_kind': 'key',
    'data_path': [],
    'data_kind': 'value',
    'cols': cols,
    'url': 'https://data.cdc.gov/resource/9mfq-cb36.json',
    'APIsubset': {'KouKou': 1, 'SFA': 1, 'Africa': 1},
}
SERIES_PRE = 'CDC.COVID.'


def main():
    print(f'{state_info=}')
    for abbrev in state_info:
        this_ds = ds_info.copy()
        this_ds['state'] = state_info[abbrev]
        this_ds['name'] = f'{state_info[abbrev]}: {ds_info["name"]}'
        this_ds['API_ID'] = (SERIES_PRE + abbrev)
        this_ds['params'] = {'state': abbrev}
        this_ds_str = json.dumps(this_ds, indent=4)
        print(this_ds_str)
        ret = dbc.client[db_nm]['APIs'].insert_one(this_ds)
        print(f'{db_nm=}')
        print(f'{ret.inserted_id=}')
        # break


if __name__ == "__main__":
    main()
