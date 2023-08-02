"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.caching as cach
import data.db_connect as dbc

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


def fetch_list():
    db_nm = dbc.setup_connection(DIV_DB)
    return dbc.fetch_all(db_nm, DIV_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=DIV_NM)


def fetch_divisions(region=None):
    """
    Fetch all regions: returns a list
    """
    db_nm = dbc.setup_connection(DIV_DB)
    if region:
        return dbc.select(db_nm, DIV_COLLECT, no_id=True,
                          filters={REGION: region},
                          sort=dbc.ASC, sort_fld=DIV_NM)
    else:
        return fetch_list()


def fetch_dict(region=None):
    divs = fetch_divisions(region=region)
    return dbc.list_to_dict(DIV_CODE, divs)


def fetch_codes():
    """
    Fetch all division codes
    """
    choices = fetch_dict()
    return list(choices.keys())


def fetch_by_code(code: str) -> dict:
    db_nm = dbc.setup_connection(DIV_DB)
    div = dbc.fetch_one(db_nm, DIV_COLLECT, no_id=True,
                        filters={DIV_CODE: code})
    if div:
        del div[STATE_LINK]
    return div


def get_choices():
    return cach.get_choices(fetch_list(), DIV_CODE, DIV_NM)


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
    print(f'{fetch_divisions()=}\n\n')
    print(f'{fetch_dict(region="NE")=}\n\n')
    print(f'{get_choices()=}\n\n')
    print(f'{fetch_by_code("NEWENG")=}')


if __name__ == '__main__':
    main()
