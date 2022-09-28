
"""
This is a rough first cut with data hard-coded.
We will refine this as it proves useful.
"""
import os
import json

import datasource.state_repo as srepo
import datasource.ds_adder as dadd

AUTH_KEY = dadd.AUTH_KEY

source = dadd.FRED

state_info = srepo.fetch_states()

cols = {
    'state': {'rename': 'State'},
    'tot_cases': {'rename': 'Total Cases', 'domain': 'cumulative'},
    'new_case': {'rename': 'New Cases', 'domain': 'total'},
    'pnew_case': {'rename': 'New Probable Cases', 'domain': 'total'},
    'tot_death': {'rename': 'Total Deaths', 'domain': 'cumulative'},
    'new_death': {'rename': 'New Deaths', 'domain': 'total'},
    'pnew_death': {'rename': 'New Probable Deaths', 'domain': 'total'},
    'created_at': {'drop': 'true'},
    'consent_cases': {'drop': 'true'},
    'consent_deaths': {'drop': 'true'}
}

ds_info = {
    AUTH_KEY: os.environ['DS_ADDER_KEY'],
    'creator': 'bulk load',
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
}
SERIES_PRE = 'CDC.COVID.'


def main():
    print(f'{state_info=}')
    for abbrev in state_info:
        this_ds = ds_info.copy()
        this_ds['state'] = state_info[abbrev]
        this_ds['name'] = f'{state_info[abbrev]}: {ds_info["name"]}'
        this_ds['API_ID'] = (SERIES_PRE + abbrev)
        this_ds_str = json.dumps(this_ds, indent=4)
        print(this_ds_str)


if __name__ == "__main__":
    main()
