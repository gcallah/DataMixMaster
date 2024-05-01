"""
This is our interface to our factors data.
"""
from common.constants import (  # noqa 401
    CODE,
    NAME,
)

import backendcore.data.db_connect as dbc

from data.collection import needs_collection

FACT_COLLECT = 'factors'

fact_cache = None
FACT_CACHE_NM = 'fact_cache'


def needs_fact_cache(fn):
    """
    Should be used to decorate any function that uses matplotlib's pyplot.
    """
    return needs_collection(fn, globals(), FACT_CACHE_NM, dbc.API_DB,
                            FACT_COLLECT)


@needs_fact_cache
def fetch_list():
    """
    Fetch all factors: returns a list.
    """
    global fact_cache
    return fact_cache.fetch_list()


@needs_fact_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global fact_cache
    return fact_cache.fetch_dict()


@needs_fact_cache
def get_choices():
    """
    For pick lists.
    """
    global fact_cache
    return fact_cache.get_choices()


@needs_fact_cache
def fetch_by_code(code: str):
    """
    Factor codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    global fact_cache
    return fact_cache.fetch_by_key(code)


@needs_fact_cache
def exists(code: str):
    """
    Is a factor with this code already in the factor DB?
    Returns True if so, else False.
    """
    global fact_cache
    return fact_cache.exists(code)


@needs_fact_cache
def clear_cache():
    global fact_cache
    return fact_cache.clear_cache()


@needs_fact_cache
def add(code: str, nm: str):
    """
    Creates a new factor.
    """
    global fact_cache
    return fact_cache.add({CODE: code, NAME: nm})


@needs_fact_cache
def delete(code: str):
    """
    Deletes a factor.
    """
    global fact_cache
    return fact_cache.delete(code)
