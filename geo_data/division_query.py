"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc

from geo_data.division_fields import (
    DIV_CODE,
    DIV_NM,
)

SUCCESS = 0
DIV_DOESNT_EXIST = -2

DIV_DB = dbc.GEO_DB
DIV_COLLECT = 'USDivisions'


def fetch_divisions():
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(DIV_DB)
    return dbc.fetch_all(db_nm, DIV_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=DIV_NM)


def fetch_divisions_as_dict():
    divs = fetch_divisions()
    return dbc.list_to_dict(DIV_CODE, divs)


def fetch_division_by_code(code: str) -> dict:
    db_nm = dbc.setup_connection(DIV_DB)
    return dbc.fetch_one(db_nm, DIV_COLLECT, no_id=True,
                         filters={DIV_CODE: code})


def get_choices():
    choices = {}
    divs = fetch_divisions_as_dict()
    for div in divs:
        choices[div] = divs[div][DIV_NM]
    return choices


"""
Right now add and del div are only used by tests, and
so don't need tests themselves.
"""
TEST_DIV_CODE = 'KASDIV'

TEST_DIV = {
    DIV_CODE: TEST_DIV_CODE,
    DIV_NM: 'Kris and Sam Division',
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
    print(f'{fetch_divisions()=}\n\n')
    print(f'{get_choices()=}\n\n')
    print(f'{fetch_division_by_code("NEWENG")=}')


if __name__ == '__main__':
    main()
