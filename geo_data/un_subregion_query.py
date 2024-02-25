"""
This is our interface to our UN Subregion data.
We never expect our users to add or delete Subregions,
so we make no provisions for that.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.un_region_consts import UN_REGION
from geo_data.un_subregion_fields import (
    UN_SUB_REG_CODE,
    UN_SUB_REG_NM,
)
from geo_data.un_subregion_consts import SUB_REG_COLLECT


SUCCESS = 0
REGION_DOESNT_EXIST = -2

SUB_REG_DB = dbc.GEO_DB

sub_reg_list = None
sub_reg_dict = None


def fetch_list():
    """
    Fetch all subregions: returns a list
    """
    global sub_reg_list
    if not sub_reg_list:
        db_nm = dbc.setup_connection(SUB_REG_DB)
        sub_reg_list = dbc.fetch_all(db_nm, SUB_REG_COLLECT, no_id=True,
                                     sort=dbc.ASC, sort_fld=UN_SUB_REG_NM)
    return deepcopy(sub_reg_list)


def fetch_dict():
    global sub_reg_dict
    if not sub_reg_dict:
        sub_reg_dict = qry.list_to_dict(UN_SUB_REG_CODE, fetch_list())
    return deepcopy(sub_reg_dict)


def fetch_by_region(reg: str):
    """
    Fetch subregions by region.
    """
    if reg is None:
        return fetch_dict()
    else:
        return qry.fetch_by_fld_val(UN_REGION, reg, fetch_dict())


def get_choices():
    return qry.get_choices(fetch_list(), UN_SUB_REG_CODE, UN_SUB_REG_NM)


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""
TEST_SUBREGION_CODE = 'GC'
TEST_REGION = 'RegionA'

TEST_SUBREGION = {
    UN_SUB_REG_CODE: TEST_SUBREGION_CODE,
    UN_SUB_REG_NM: 'Gene Callahan SubRegion',
    UN_REGION: TEST_REGION,
}


def add(subregion_dict):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.insert_doc(db_nm, SUB_REG_COLLECT, subregion_dict)


def delete(subreg_code):
    db_nm = dbc.setup_connection(SUB_REG_DB)
    return dbc.del_one(db_nm, SUB_REG_COLLECT, {UN_SUB_REG_CODE: subreg_code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of un subregion data module.")
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
