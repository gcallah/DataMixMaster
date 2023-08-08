"""
This is our interface to our un region data.
We never expect our users to add or delete regions,
so we make no provisions for that.
"""
import data.db_connect as dbc
import data.query as qry

from geo_data.un_region_fields import (
    UN_REGION_CODE,
    UN_REGION_NM,
)

SUCCESS = 0
REGION_DOESNT_EXIST = -2

UN_REGION_DB = dbc.GEO_DB
UN_REGION_COLLECT = 'UNRegions'


def fetch_list():
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(UN_REGION_DB)
    return dbc.fetch_all(db_nm, UN_REGION_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=UN_REGION_NM)


def fetch_dict():
    regions = fetch_list()
    return qry.list_to_dict(UN_REGION_CODE, regions)


def get_choices():
    choices = {}
    regs = fetch_dict()
    for reg in regs:
        choices[reg] = regs[reg][UN_REGION_NM]
    return choices


def fetch_codes():
    """
    Fetch all region codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del un regions are only used by tests, and
so don't need tests themselves.
"""
TEST_REGION_CODE = 'GC'

TEST_REGION = {
    UN_REGION_NM: TEST_REGION_CODE,
}


def add(region_dict):
    db_nm = dbc.setup_connection(UN_REGION_DB)
    return dbc.insert_doc(db_nm, UN_REGION_COLLECT, region_dict)


def delete(reg_code):
    db_nm = dbc.setup_connection(UN_REGION_DB)
    return dbc.del_one(db_nm, UN_REGION_COLLECT, {UN_REGION_CODE: reg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un region data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
