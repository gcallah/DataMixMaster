"""
This is our interface to our us can_prov data.
We never expect our users to add or delete can_provs,
so we make no provisions for that.
"""
from backendcore.data.db_connect import GEO_DB

from backendcore.data.caching import needs_cache, get_cache

from geo_data.can_prov_fields import (
    CAN_PROV_CODE,
    CAN_PROV_NM,
    CAN_PROV_TYPE,
    REGION,
    WIKIDATA_ID,
)

CAN_PROV_DB = GEO_DB
CAN_PROV_COLLECT = 'CanProvinces'


def needs_can_prov_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, CAN_PROV_COLLECT, CAN_PROV_DB,
                       CAN_PROV_COLLECT, key_fld=CAN_PROV_CODE)


@needs_can_prov_cache
def fetch_list():
    """
    Fetch all Canadian provinces: returns a list
    """
    return get_cache(CAN_PROV_COLLECT).fetch_list()


@needs_can_prov_cache
def fetch_dict():
    return get_cache(CAN_PROV_COLLECT).fetch_dict()


@needs_can_prov_cache
def fetch_by_region(region_code: str) -> dict:
    return get_cache(CAN_PROV_COLLECT).fetch_by_fld_val(REGION, region_code)


@needs_can_prov_cache
def get_choices():
    return get_cache(CAN_PROV_COLLECT).get_choices()


def get_wiki_ids():  # For more info lookup
    wids = []
    provs = fetch_list()
    for prov in provs:
        wid = prov.get(WIKIDATA_ID)
        if wid is not None:
            wids.append(prov[WIKIDATA_ID])
    return wids


"""
Right now add and del provinces are only used by tests, and
so don't need tests themselves.
"""
TEST_CAN_PROV_CODE = 'GC'
TEST_WID = 'Q1959'

TEST_CAN_PROV = {
    CAN_PROV_CODE: TEST_CAN_PROV_CODE,
    CAN_PROV_NM: 'Province du Callahan',
    CAN_PROV_TYPE: 'Province',
    WIKIDATA_ID: TEST_WID,
}


@needs_can_prov_cache
def add(can_prov_dict):
    return get_cache(CAN_PROV_COLLECT).add(can_prov_dict)


@needs_can_prov_cache
def delete(code):
    return get_cache(CAN_PROV_COLLECT).delete(code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of Canadian province data module.")
    print(f'{get_choices()=}')
    # print(f'{fetch_list()=}')


if __name__ == '__main__':
    main()
