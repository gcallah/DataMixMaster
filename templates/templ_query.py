"""
This is our interface to our us sample data.
We never expect our users to add or delete samples,
so we make no provisions for that.
"""
# import backendcore.data.db_connect as dbc

from data.caching import needs_cache, get_cache

from templates.templ_fields import (
    SAMPLE_CODE,
    SAMPLE_NAME,
)

SAMPLE_DB = 'testDB'  # dbc.someDB
SAMPLE_COLLECT = 'CanRegions'


def needs_sample_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, SAMPLE_COLLECT, SAMPLE_DB,
                       SAMPLE_COLLECT, key_fld=SAMPLE_CODE)


def is_valid(code):
    samples = fetch_dict()
    return code in samples


@needs_sample_cache
def fetch_list():
    """
    Fetch all samples: returns a list
    """
    return get_cache(SAMPLE_COLLECT).fetch_list()


@needs_sample_cache
def fetch_dict():
    return get_cache(SAMPLE_COLLECT).fetch_dict()


@needs_sample_cache
def get_choices():
    return get_cache(SAMPLE_COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all sample codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del samples are only used by tests, and
so don't need tests themselves.
"""
TEST_SAMPLE_CODE = 'GC'

TEST_SAMPLE = {
    SAMPLE_CODE: TEST_SAMPLE_CODE,
    SAMPLE_NAME: 'Region du Callahan le Magnifique',
}


@needs_sample_cache
def add(sample_dict):
    return get_cache(SAMPLE_COLLECT).add(sample_dict)


@needs_sample_cache
def delete(reg_code):
    return get_cache(SAMPLE_COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of sample data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
