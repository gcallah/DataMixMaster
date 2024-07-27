"""
This is our interface to some servicer_perf data.
"""
from backendcore.data.caching import needs_cache, get_cache

from sfa.servicer_perf.fields import (
    DATE,
    ORIGINAL_UPB,
)

DB = 'sfaDB'  # dbc.someDB
COLLECT = 'servicer_perf'


def needs_servicer_perf_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=DATE, sort_fld=DATE)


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


TEST_DATE = 'lol'

TEST_SAMPLE = {
    DATE: TEST_DATE,
    ORIGINAL_UPB: 13,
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
