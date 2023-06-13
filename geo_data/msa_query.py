"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.msa_fields import (
    FIPS, FIPS_LEN, MSA_NM, STATES,
)

SUCCESS = 0
MSA_DOESNT_EXIST = -2

MSA_DB = dbc.GEO_DB
MSA_COLLECT = 'MSAs'
STATE_LEN = 2

TEST_STATE = 'CT'

TEST_MSA = {
    STATES: [TEST_STATE],
    MSA_NM: 'Xanadu',
    FIPS: '9' * FIPS_LEN,
}


def fetch_msas(state=None):
    """
    Fetch all msas: returns a list
    """
    filters = {}
    if state:
        filters = dbc.create_in_filter(STATES, [state])
    db_nm = dbc.setup_connection(MSA_DB)
    msa_list = dbc.select(db_nm, MSA_COLLECT, no_id=True,
                          filters=filters,
                          sort=dbc.ASC, sort_fld=MSA_NM)
    return msa_list


def fetch_msas_as_dict(state=None):
    msas = fetch_msas(state)
    return dbc.list_to_dict(FIPS, msas)


def fetch_msa_by_fips(fips: str) -> dict:
    db_nm = dbc.setup_connection(MSA_DB)
    return dbc.fetch_one(db_nm, MSA_COLLECT, no_id=True,
                         filters={FIPS: fips})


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


def add_msa(msa_dict):
    db_nm = dbc.setup_connection(MSA_DB)
    return dbc.insert_doc(db_nm, MSA_COLLECT, msa_dict)


def del_msa(fips):
    db_nm = dbc.setup_connection(MSA_DB)
    return dbc.del_one(db_nm, MSA_COLLECT, {FIPS: fips})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_msa_by_fips("49740")=}')
    print(f'{fetch_msas(state="CT")=}')


if __name__ == '__main__':
    main()
