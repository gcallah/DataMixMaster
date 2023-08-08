"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
import data.db_connect as dbc
import data.query as qry

from geo_data.un_subregion_fields import (UN_SUBREGION)
from geo_data.un_countries_fields import (
    UN_COUNTRY_CODE,
    UN_COUNTRY_NM,
)


SUCCESS = 0
COUNTRY_DOESNT_EXIST = -2

COUNTRY_DB = dbc.GEO_DB
COUNTRY_COLLECT = 'UNCountries'


def fetch_map(subregion=None):
    """
    Fetch all countries: returns a list
    """
    db_nm = dbc.setup_connection(COUNTRY_DB)
    filters = {}
    if subregion:
        filters = {UN_SUBREGION: subregion}
    return dbc.select(db_nm, COUNTRY_COLLECT, no_id=True, filters=filters,
                      sort=dbc.ASC, sort_fld=UN_COUNTRY_NM)


def fetch_list(subregion=None):
    """
    Fetch all countries: returns a list
    """
    db_nm = dbc.setup_connection(COUNTRY_DB)
    filters = {}
    if subregion:
        filters = {UN_SUBREGION: subregion}
    return dbc.select(db_nm, COUNTRY_COLLECT, no_id=True, filters=filters,
                      sort=dbc.ASC, sort_fld=UN_COUNTRY_NM)


def fetch_dict(subregion=None):
    subregions = fetch_list(subregion)
    return qry.list_to_dict(UN_COUNTRY_CODE, subregions)


def get_choices():
    choices = {}
    regs = fetch_dict()
    for reg in regs:
        choices[reg] = regs[reg][UN_COUNTRY_NM]
    return choices


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_COUNTRY_CODE = 'GC'

TEST_COUNTRY = {
    UN_COUNTRY_CODE: TEST_COUNTRY_CODE,
    UN_COUNTRY_NM: 'Gene Callahan Country',
    UN_SUBREGION: '[SubRegion]()',
}


def add(country_dict):
    db_nm = dbc.setup_connection(COUNTRY_DB)
    return dbc.insert_doc(db_nm, COUNTRY_COLLECT, country_dict)


def delete(country_code):
    db_nm = dbc.setup_connection(COUNTRY_DB)
    return dbc.del_one(db_nm, COUNTRY_COLLECT, {UN_COUNTRY_CODE: country_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un country data module.")
    print(f'{fetch_list("NAMERICA")=}')


if __name__ == '__main__':
    main()
