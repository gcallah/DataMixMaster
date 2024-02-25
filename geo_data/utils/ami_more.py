"""
Read county populations and areas per state into our DB.
"""
import sys

from backendcore.data.fields import (
    MORE_INFO,
)

import backendcore.data.db_connect as dbc

import geo_data.county_query as cqry
import geo_data.state_query as sqry

from geo_data.ami_query import AMI_DB, AMI_COLLECT
from geo_data.ami_fields import (
    COUNTY_NM,
    FIPS,
    STATE,
)

MAND_ARGS = 1
USAGE = 'ami_more.py [2-LETTER STATE]'
STATE_ARG = 1
BASE_URL = 'https://en.wikipedia.org/wiki'
SAMPLE_URL = f'{BASE_URL}/Fairfield_County%2C_Connecticut'
COMMA = '%2C'
MORE_INFO_VAL = 'County Info'


def fix_county_nm(county_nm):
    # 'Parish' to run Louisiana.
    # if not county_nm.endswith('County'):
    if not county_nm.endswith('Parish'):
        return None
    else:
        return county_nm.replace(' ', '_')


def insert_more_info(state_nm, amis):
    for fips in amis:
        filters = {FIPS: fips}
        print(f'{filters=}')
        county_nm = amis[fips][COUNTY_NM]
        county_nm = fix_county_nm(county_nm)
        if not county_nm:
            continue
        print(f'{county_nm=}')
        url_suffix = f'{county_nm}{COMMA}_{state_nm}'
        more_info_url = f'{BASE_URL}/{url_suffix}'
        print(f'{more_info_url=}')
        more_info_val = f'[{MORE_INFO_VAL}]({more_info_url})'
        print(f'{more_info_val=}')
        dbc.update_fld_for_many(AMI_DB, AMI_COLLECT, filters,
                                MORE_INFO, more_info_val)


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    print(f'Running county more info load for {state=}')
    assert sqry.state_exists(state)
    state_nm = sqry.get_state_nm(state)
    print(f'{state_nm=}')
    counties = cqry.fetch_dict(state=state)
    print(f'{counties=}')
    insert_more_info(state_nm, counties)


if __name__ == '__main__':
    main()
