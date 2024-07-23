"""
This is our interface to our msa data.
We never expect our users to add or delete msa,
so we make no provisions for that.
"""
from backendcore.data.db_connect import GEO_DB
from backendcore.data.caching import needs_cache, get_cache

from geo_data.msa_fields import (
    FIPS, FIPS_LEN, MSA_NM, STATES,
)

SUCCESS = 0
MSA_DOESNT_EXIST = -2

MSA_DB = GEO_DB
MSA_COLLECT = 'MSAs'
STATE_LEN = 2

TEST_STATE = 'CT'


def needs_msa_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, MSA_COLLECT, MSA_DB, MSA_COLLECT,
                       key_fld=FIPS, sort_fld=MSA_NM)


@needs_msa_cache
def fetch_list():
    """
    Fetch all msas: returns a list
    """
    return get_cache(MSA_COLLECT).fetch_list()


@needs_msa_cache
def fetch_dict():
    return get_cache(MSA_COLLECT).fetch_dict()


@needs_msa_cache
def fetch_by_state(state: str) -> dict:
    return get_cache(MSA_COLLECT).fetch_by_fld_val(STATES, state,
                                                   test_membership=True)


@needs_msa_cache
def fetch_by_code(fips: str) -> dict:
    return get_cache(MSA_COLLECT).fetch_by_key(fips)


"""
Right now add and del msa are only used by tests, and
so don't need tests themselves.
"""

TEST_FIPS = '0' * FIPS_LEN
TEST_MSA = {
    FIPS: TEST_FIPS,
    MSA_NM: 'We built this city',
    STATES: [TEST_STATE],
}


@needs_msa_cache
def clear_cache():
    return get_cache(MSA_COLLECT).clear_collections()


@needs_msa_cache
def add(msa_dict):
    return get_cache(MSA_COLLECT).add(msa_dict)


@needs_msa_cache
def delete(fips):
    return get_cache(MSA_COLLECT).delete(fips)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of msa data module.")
    print(f'{fetch_by_code("49740")=}')
    print(f'{fetch_list()=}')
    print(f'{fetch_by_state("CT")=}')


if __name__ == '__main__':
    main()
