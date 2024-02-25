"""
This is our interface to our us region data.
We never expect our users to add or delete regions,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.region_fields import (
    DIV_LINK,
    REGION_CODE,
    REGION_NM,
)

SUCCESS = 0
REGION_DOESNT_EXIST = -2

REGION_DB = dbc.GEO_DB
REGION_COLLECT = 'USRegions'


def is_valid(code):
    regions = fetch_dict()
    return code in regions


def fetch_list():
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.fetch_all(db_nm, REGION_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=REGION_NM)


def fetch_regions():
    """
    For backwards compatibility: eliminate when safe.
    """
    return fetch_list()


def fetch_dict():
    regions = fetch_list()
    return qry.list_to_dict(REGION_CODE, regions)


def get_choices():
    return qry.get_choices(fetch_list(), REGION_CODE, REGION_NM)


def fetch_codes():
    """
    Fetch all region codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del regions are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    REGION_CODE: TEST_REGION_CODE,
    REGION_NM: 'Gene Callahan Region',
    DIV_LINK: '[Divisions]()',
}


def add(region_dict):
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.insert_doc(db_nm, REGION_COLLECT, region_dict)


def delete(reg_code):
    db_nm = dbc.setup_connection(REGION_DB)
    return dbc.del_one(db_nm, REGION_COLLECT, {REGION_CODE: reg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of us region data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
