"""
This is our interface to our factors data.
"""
from common.constants import (  # noqa 401
    CODE,
    NAME,
)

import backendcore.data.db_connect as dbc
from backendcore.data.caching import needs_cache, get_cache

SEC_TYPE_COLLECT = 'security_types'


def needs_sec_type_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, SEC_TYPE_COLLECT, dbc.SFA_DB, SEC_TYPE_COLLECT)


def get_default():
    return 'GEN'


@needs_sec_type_cache
def fetch_list():
    """
    Fetch all factors: returns a list.
    """
    return get_cache(SEC_TYPE_COLLECT).fetch_list()


@needs_sec_type_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    return get_cache(SEC_TYPE_COLLECT).fetch_dict()


@needs_sec_type_cache
def get_choices():
    """
    For pick lists.
    """
    return get_cache(SEC_TYPE_COLLECT).get_choices()


@needs_sec_type_cache
def fetch_by_code(code: str):
    """
    Factor codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    return get_cache(SEC_TYPE_COLLECT).fetch_by_key(code)


@needs_sec_type_cache
def exists(code: str):
    """
    Is a factor with this code already in the factor DB?
    Returns True if so, else False.
    """
    return get_cache(SEC_TYPE_COLLECT).exists(code)


@needs_sec_type_cache
def clear_cache():
    return get_cache(SEC_TYPE_COLLECT).clear_cache()


@needs_sec_type_cache
def add(code: str, nm: str):
    """
    Creates a new factor.
    """
    return get_cache(SEC_TYPE_COLLECT).add({CODE: code, NAME: nm})


@needs_sec_type_cache
def delete(code: str):
    """
    Deletes a factor.
    """
    return get_cache(SEC_TYPE_COLLECT).delete(code)


def main():
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
