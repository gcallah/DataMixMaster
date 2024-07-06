"""
This is our interface to our us sample data.
We never expect our users to add or delete samples,
so we make no provisions for that.
"""
# import backendcore.data.db_connect as dbc

from data.caching import needs_cache, get_cache

from templates.fields import (
    CODE,
    NAME,
)

DB = 'testDB'  # dbc.someDB
COLLECT = 'CanRegions'


def needs_sample_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=CODE)


def is_valid(code):
    samples = fetch_dict()
    return code in samples


@needs_sample_cache
def fetch_list():
    """
    Fetch all samples: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_sample_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_sample_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all sample codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_sample_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(term)


TEST_CODE = 'GC'

TEST_SAMPLE = {
    CODE: TEST_CODE,
    NAME: 'Region du Callahan le Magnifique',
}


@needs_sample_cache
def add(sample_dict, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).add(sample_dict)


@needs_sample_cache
def delete(reg_code, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).delete(reg_code)


@needs_sample_cache
def update(code, update_dict, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of sample data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
