"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.division_fields import (
    DIV_CODE,
    DIV_NM,
    REGION,
    STATE_LINK,
)

SUCCESS = 0
DIV_DOESNT_EXIST = -2

DIV_DB = dbc.GEO_DB
DIV_COLLECT = 'USDivisions'

div_list = None
div_dict = None


def is_valid(code):
    divisions = fetch_dict()
    return code in divisions


def fetch_list():
    global div_list
    if not div_list:
        db_nm = dbc.setup_connection(DIV_DB)
        return dbc.fetch_all(db_nm, DIV_COLLECT, no_id=True,
                             sort=dbc.ASC, sort_fld=DIV_NM)
    return deepcopy(div_list)


def fetch_dict():
    global div_dict
    if not div_dict:
        div_dict = qry.list_to_dict(DIV_CODE, fetch_list())
    return deepcopy(div_dict)


def fetch_by_region(region):
    """
    Fetch divisions: returns a list
    """
    divs = fetch_dict()
    return qry.fetch_by_fld_val(REGION, region, divs)


def fetch_codes():
    """
    Fetch all division codes
    """
    choices = fetch_dict()
    return list(choices.keys())


def fetch_by_code(code: str) -> dict:
    divs = fetch_dict()
    return divs.get(code, None)


def get_choices():
    return qry.get_choices(fetch_list(), DIV_CODE, DIV_NM)


"""
Right now add and del div are only used by tests, and
so don't need tests themselves.
"""
TEST_DIV_CODE = 'KASDIV'
TEST_DIV_NM = 'Kris and Sam Division'
TEST_REGION = 'KA'

TEST_DIV = {
    DIV_CODE: TEST_DIV_CODE,
    DIV_NM: TEST_DIV_NM,
    REGION: TEST_REGION,
    STATE_LINK: '[Some link](https://somewhere.com)'
}


def add_div(div_dict):
    db_nm = dbc.setup_connection(DIV_DB)
    return dbc.insert_doc(db_nm, DIV_COLLECT, div_dict)


def del_div(reg_code):
    db_nm = dbc.setup_connection(DIV_DB)
    return dbc.del_one(db_nm, DIV_COLLECT, {DIV_CODE: reg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_list()=}\n\n')
    print(f'{fetch_dict()}\n\n')
    print(f'{get_choices()=}\n\n')
    print(f'{fetch_by_code("NEWENG")=}')


if __name__ == '__main__':
    main()
