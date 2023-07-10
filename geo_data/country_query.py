"""
This is our interface to our countries data.
We never expect our users to add or delete countries (unless
Putin signs up!) so we make no provisions for that.
"""
from copy import deepcopy

from common.api_consts import CNTRY_CODE, CNTRY_CODE2, CNTRY_NM

import data.db_connect as dbc

SUCCESS = 0
CNTRY_DOESNT_EXIST = -2

CNTRY_DB = dbc.GEO_DB
CNTRY_COLLECT = 'UNCountries'

TEST_CNTRY_CODE = 'FDN'

TEST_COUNTRY = {
    CNTRY_CODE: TEST_CNTRY_CODE,
    CNTRY_NM: 'Freedonia',
    CNTRY_CODE2: 'FD',
}


country_list = None
country_dict = None
choices = None


def fetch_list():
    """
    Fetch all countries: returns a list.
    """
    global country_list
    if not country_list:
        country_list = []
        db_nm = dbc.setup_connection(CNTRY_DB)
        raw_cntry_list = dbc.fetch_all(db_nm, CNTRY_COLLECT, no_id=True,
                                       sort=dbc.ASC, sort_fld=CNTRY_NM)
        for cntry in raw_cntry_list:
            country_list.append(cntry)
    return deepcopy(country_list)


def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global country_dict
    if not country_dict:
        country_dict = {}
        cntry_list = fetch_list()
        for cntry in cntry_list:
            country_dict[cntry[CNTRY_CODE]] = cntry
    return deepcopy(country_dict)


def get_choices() -> dict:
    global choices
    if not choices:
        choices = {}
        nations = fetch_list()
        for nation in nations:
            choices[nation[CNTRY_CODE]] = nation[CNTRY_NM]
    return deepcopy(choices)


def country_exists(code: str) -> bool:
    choices = get_choices()
    return code in choices


"""
Right now add and delete country are only used by tests, and
so don't need tests themselves.
"""


def add(cntry):
    db_nm = dbc.setup_connection(CNTRY_DB)
    return dbc.insert_doc(db_nm, CNTRY_COLLECT, cntry)


def delete(cntry):
    db_nm = dbc.setup_connection(CNTRY_DB)
    return dbc.del_one(db_nm, CNTRY_COLLECT, cntry)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of country data module.")
    print('\n***************\n')
    print(f'{fetch_list()=}')
    print('\n***************\n')
    print(f'{fetch_dict()=}')
    print('\n***************\n')
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
