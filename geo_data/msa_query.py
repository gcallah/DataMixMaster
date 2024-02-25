"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.msa_fields import (
    FIPS, FIPS_LEN, MSA_NM, STATES,
)

SUCCESS = 0
MSA_DOESNT_EXIST = -2

MSA_DB = dbc.GEO_DB
MSA_COLLECT = 'MSAs'
STATE_LEN = 2

TEST_STATE = 'CT'


msa_list = None
msa_dict = None


def fetch_list():
    """
    Fetch all msas: returns a list
    """
    global msa_list
    if not msa_list:
        db_nm = dbc.setup_connection(MSA_DB)
        msa_list = dbc.fetch_all(db_nm, MSA_COLLECT,
                                 no_id=True,
                                 sort=dbc.ASC,
                                 sort_fld=MSA_NM)
    return deepcopy(msa_list)


def fetch_dict():
    global msa_dict
    if not msa_dict:
        msas = fetch_list()
        msa_dict = qry.list_to_dict(FIPS, msas)
    return deepcopy(msa_dict)


def fetch_by_state(state: str) -> dict:
    msas = fetch_dict()
    return qry.fetch_by_fld_val(STATES, state, msas,
                                test_membership=True)


def fetch_by_code(fips: str) -> dict:
    msas = fetch_dict()
    return msas.get(fips, None)


def fetch_msa_by_fips(fips: str) -> dict:
    """
    Exists for backwards compatibility.
    """
    return fetch_by_code(fips)


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""

TEST_FIPS = '0' * FIPS_LEN
TEST_MSA = {
    FIPS: TEST_FIPS,
    MSA_NM: 'We built this city',
    STATES: [TEST_STATE],
}


def clear_cache():
    global msa_list
    global msa_dict
    msa_list = None
    msa_dict = None


def add(msa_dict):
    db_nm = dbc.setup_connection(MSA_DB)
    ret = dbc.insert_doc(db_nm, MSA_COLLECT, msa_dict)
    clear_cache()
    return ret


def delete(fips):
    db_nm = dbc.setup_connection(MSA_DB)
    ret = dbc.del_one(db_nm, MSA_COLLECT, {FIPS: fips})
    clear_cache()
    return ret


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_by_code("49740")=}')
    print(f'{fetch_list()=}')
    print(f'{fetch_by_state("CT")=}')


if __name__ == '__main__':
    main()
