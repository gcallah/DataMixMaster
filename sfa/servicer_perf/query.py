"""
This is our interface to some servicer_perf data.
"""
from backendcore.data.caching import needs_cache, get_cache

from sfa.servicer_perf.fields import (
    OBJ_ID_NM,
    SERVICER,
)
import sfa.servicer_perf.fields as flds

DB = 'sfaDB'  # dbc.someDB
COLLECT = 'servicer_perf'
KEY_FLD = OBJ_ID_NM
SORT_FLD = SERVICER


def needs_servicer_perf_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=KEY_FLD,
                       sort_fld=SORT_FLD, no_id=False)


def is_valid(code):
    servicer_perf = fetch_dict()
    return code in servicer_perf


@needs_servicer_perf_cache
def fetch_list():
    """
    Fetch all sfa.servicer_perf: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_servicer_perf_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_servicer_perf_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all servicer_perf codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_servicer_perf_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(term)


@needs_servicer_perf_cache
def fetch_by_fields(params):
    init_dict = fetch_dict()
    if not params:
        return init_dict
    final_dict = {}
    for key, entry in init_dict.items():
        to_add = True
        for param_key in params:
            print(f'{param_key=}')
            print(f'{params[param_key]=}')
            print(f'{entry[param_key]=}')
            if str(entry[param_key]) not in params[param_key]:
                to_add = False
        if to_add:
            final_dict[key] = entry
    return final_dict


TEST_KEY_FLD = '123123'

TEST_SAMPLE = {
    OBJ_ID_NM: TEST_KEY_FLD,
    flds.ORIGINAL_UPB: 13,
    SERVICER: 'Test servicer',
    flds.AGENCY: 'Test agency',
    flds.COUPON: '2',
    flds.DATE: '2024-07-31',
}


@needs_servicer_perf_cache
def add(servicer_perf_dict):
    return get_cache(COLLECT).add(servicer_perf_dict)


@needs_servicer_perf_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_servicer_perf_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of servicer_perf data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
