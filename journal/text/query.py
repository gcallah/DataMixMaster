"""
This is our interface to our us text data.
We never expect our users to add or delete texts,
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


def needs_text_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=CODE)


def is_valid(code):
    texts = fetch_dict()
    return code in texts


@needs_text_cache
def fetch_list():
    """
    Fetch all texts: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_text_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_text_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all text codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
Right now add and del texts are only used by tests, and
so don't need tests themselves.
"""
TEST_CODE = 'GC'

TEST_SAMPLE = {
    CODE: TEST_CODE,
    NAME: 'Region du Callahan le Magnifique',
}


@needs_text_cache
def add(text_dict):
    return get_cache(COLLECT).add(text_dict)


@needs_text_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of text data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
