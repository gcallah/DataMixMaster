"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.census_tract_fields import (
    CENSUS_TRACT,
)

SUCCESS = 0
CTRACT_DOESNT_EXIST = -2

CTRACT_DB = dbc.GEO_DB
CTRACT_COLLECT = 'USCensusTracts'


def fetch_list():
    """
    Fetch all census tracts: returns a list
    """
    db_nm = dbc.setup_connection(CTRACT_DB)
    return dbc.fetch_all(db_nm, CTRACT_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=CENSUS_TRACT)


def fetch_dict():
    ctracts = fetch_list()
    return dbc.list_to_dict(CENSUS_TRACT, ctracts)


"""
Right now add and del are only used by tests, and
so don't need tests themselves.
"""
TEST_CENSUS_TRACT = 'GC'

TEST_CTRACT = {
    CENSUS_TRACT: TEST_CENSUS_TRACT,
}


def add(ctract_dict):
    db_nm = dbc.setup_connection(CTRACT_DB)
    return dbc.insert_doc(db_nm, CTRACT_COLLECT, ctract_dict)


def delete(ctract):
    db_nm = dbc.setup_connection(CTRACT_DB)
    return dbc.del_one(db_nm, CTRACT_COLLECT, {CENSUS_TRACT: ctract})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of census tract data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
