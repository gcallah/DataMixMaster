"""
This is our interface to our us can_prov data.
We never expect our users to add or delete can_provs,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc

from data.collection import needs_collection

from geo_data.can_prov_fields import (
    CAN_PROV_CODE,
    CAN_PROV_NM,
    CAN_PROV_TYPE,
)

CAN_PROV_DB = dbc.GEO_DB
CAN_PROV_COLLECT = 'CanProvinces'

can_prov_cache = None
CAN_PROV_CACHE_NM = 'can_prov_cache'


def needs_can_prov_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_collection(fn, globals(), CAN_PROV_CACHE_NM, CAN_PROV_DB,
                            CAN_PROV_COLLECT, key_fld=CAN_PROV_CODE)


@needs_can_prov_cache
def fetch_list():
    """
    Fetch all Canadian provinces: returns a list
    """
    global can_prov_cache
    return can_prov_cache.fetch_list()


@needs_can_prov_cache
def fetch_dict():
    global can_prov_cache
    return can_prov_cache.fetch_dict()


@needs_can_prov_cache
def get_choices():
    global can_prov_cache
    return can_prov_cache.get_choices()


"""
Right now add and del provinces are only used by tests, and
so don't need tests themselves.
"""
TEST_CAN_PROV_CODE = 'GC'

TEST_CAN_PROV = {
    CAN_PROV_CODE: TEST_CAN_PROV_CODE,
    CAN_PROV_NM: 'Province du Callahan',
    CAN_PROV_TYPE: 'Province',
}


def add(can_prov_dict):
    db_nm = dbc.setup_connection(CAN_PROV_DB)
    return dbc.insert_doc(db_nm, CAN_PROV_COLLECT, can_prov_dict)


def delete(code):
    db_nm = dbc.setup_connection(CAN_PROV_DB)
    return dbc.del_one(db_nm, CAN_PROV_COLLECT, {CAN_PROV_CODE: code})


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of us can_prov data module.")
    print(f'{get_choices()=}')
    print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
