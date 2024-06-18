"""
This is our interface to our us submissions data.
We never expect our users to add or delete submissionss,
so we make no provisions for that.
"""
# import backendcore.data.db_connect as dbc

from data.caching import needs_cache, get_cache

from templates.fields import (
    CODE,
    NAME,
)

DB = 'journalDB'
COLLECT = 'manuscripts'


def needs_submissions_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=CODE)


def is_valid(code):
    mans = fetch_dict()
    return code in mans


@needs_submissions_cache
def fetch_list():
    """
    Fetch all submissionss: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_submissions_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_submissions_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all submissions codes
    """
    choices = get_choices()
    return list(choices.keys())


"""
These should get tests, since the editor will use them.
"""
TEST_CODE = 'GC'

TEST_SAMPLE = {
    CODE: TEST_CODE,
    NAME: 'Region du Kaufman le Magnifique',
}


@needs_submissions_cache
def add(submissions_dict):
    return get_cache(COLLECT).add(submissions_dict)


@needs_submissions_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of submissions data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
