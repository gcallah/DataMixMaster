"""
This is our interface to our us can_prov data.
We never expect our users to add or delete can_provs,
so we make no provisions for that.
"""
import backendcore.data.db_connect as dbc
import data.query as qry

from geo_data.can_prov_fields import (
    CAN_PROV_CODE,
    CAN_PROV_NM,
    CAN_PROV_TYPE,
)

CAN_PROV_DB = dbc.GEO_DB
CAN_PROV_COLLECT = 'CanProvinces'


def is_valid(code):
    can_provs = fetch_dict()
    return code in can_provs


def fetch_list():
    """
    Fetch all can_provs: returns a list
    """
    db_nm = dbc.setup_connection(CAN_PROV_DB)
    print(f'{db_nm=}')
    return dbc.fetch_all(db_nm, CAN_PROV_COLLECT, no_id=True,
                         sort=dbc.ASC, sort_fld=CAN_PROV_NM)


def fetch_can_provs():
    """
    For backwards compatibility: eliminate when safe.
    """
    return fetch_list()


def fetch_dict():
    can_provs = fetch_list()
    return qry.list_to_dict(CAN_PROV_CODE, can_provs)


def get_choices():
    return qry.get_choices(fetch_list(), CAN_PROV_CODE, CAN_PROV_NM)


def fetch_codes():
    """
    Fetch all can_prov codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del can_provs are only used by tests, and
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
