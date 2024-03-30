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

FACT_COLLECT = 'factors'

fact_collect = None


def needs_fact_collection(fn):
    """
    Should be used to decorate any function that uses matplotlib's pyplot.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        global fact_collect
        if not fact_collect:
            fact_collect = DataCollection(dbc.API_DB, FACT_COLLECT)
        return fn(*args, **kwargs)
    return wrapper


@needs_fact_collection
def fetch_list():
    """
    Fetch all factors: returns a list.
    """
    global fact_collect
    return fact_collect.fetch_list()


@needs_fact_collection
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global fact_collect
    return fact_collect.fetch_dict()


@needs_fact_collection
def get_choices():
    """
    For pick lists.
    """
    global fact_collect
    return fact_collect.get_choices()


@needs_fact_collection
def fetch_by_code(code: str):
    """
    Factor codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    global fact_collect
    return fact_collect.fetch_by_key(code)


@needs_fact_collection
def exists(code: str):
    """
    Is a factor with this code already in the factor DB?
    Returns True if so, else False.
    """
    global fact_collect
    return fact_collect.exists(code)


@needs_fact_collection
def clear_cache():
    global fact_collect
    return fact_collect.clear_cache()


@needs_fact_collection
def add(code: str, nm: str):
    """
    Creates a new factor.
    """
    global fact_collect
    return fact_collect.add({CODE: code, NAME: nm})


@needs_fact_collection
def delete(code: str):
    """
    Deletes a factor.
    """
    global fact_collect
    return fact_collect.delete(code)
