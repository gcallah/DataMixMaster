"""
This is our interface to our factors data.
"""
from functools import wraps

from common.constants import (  # noqa 401
    CODE,
    NAME,
)

import backendcore.data.db_connect as dbc

from data.collection import DataCollection

SEC_TYPE_COLLECT = 'security_types'

sec_type_collect = None


def needs_sec_type_collection(fn):
    """
    Should be used to decorate any function that uses matplotlib's pyplot.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        global sec_type_collect
        if not sec_type_collect:
            sec_type_collect = DataCollection(dbc.SFA_DB, SEC_TYPE_COLLECT)
        return fn(*args, **kwargs)
    return wrapper


def get_default():
    return 'GEN'


@needs_sec_type_collection
def fetch_list():
    """
    Fetch all factors: returns a list.
    """
    global sec_type_collect
    return sec_type_collect.fetch_list()


@needs_sec_type_collection
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global sec_type_collect
    return sec_type_collect.fetch_dict()


@needs_sec_type_collection
def get_choices():
    """
    For pick lists.
    """
    global sec_type_collect
    return sec_type_collect.get_choices()


@needs_sec_type_collection
def fetch_by_code(code: str):
    """
    Factor codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    global sec_type_collect
    return sec_type_collect.fetch_by_key(code)


@needs_sec_type_collection
def exists(code: str):
    """
    Is a factor with this code already in the factor DB?
    Returns True if so, else False.
    """
    global sec_type_collect
    return sec_type_collect.exists(code)


@needs_sec_type_collection
def clear_cache():
    global sec_type_collect
    return sec_type_collect.clear_cache()


@needs_sec_type_collection
def add(code: str, nm: str):
    """
    Creates a new factor.
    """
    global sec_type_collect
    return sec_type_collect.add({CODE: code, NAME: nm})


@needs_sec_type_collection
def delete(code: str):
    """
    Deletes a factor.
    """
    global sec_type_collect
    return sec_type_collect.delete(code)


def main():
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
