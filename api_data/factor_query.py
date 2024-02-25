"""
This is our interface to our factors data.
"""
from copy import deepcopy

from common.constants import (
    CODE,
    NAME,
    SUCCESS,
)

import backendcore.data.db_connect as dbc
import data.query as qry

FACT_EXISTS = -1
FACT_DOESNT_EXIST = -2

FACT_COLLECT = 'factors'

fact_list = None
fact_dict = None


def fetch_list():
    """
    Fetch all factors: returns a list.
    """
    global fact_list
    if not fact_list:
        db_nm = dbc.setup_connection(dbc.API_DB)
        fact_list = dbc.fetch_all(db_nm, FACT_COLLECT, no_id=True,
                                  sort=dbc.ASC, sort_fld=NAME)
    return deepcopy(fact_list)


def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary than a list!
    """
    global fact_dict
    if not fact_dict:
        fact_dict = qry.list_to_dict(CODE, fetch_list())
    return deepcopy(fact_dict)


def get_choices():
    """
    For pick lists.
    """
    return qry.get_choices(fetch_list(), CODE, NAME)


def fetch_by_code(code: str):
    """
    Factor codes must be unique in our db, so we can fetch a unique
    record based on just the code.
    """
    fact_dict = fetch_dict()
    return fact_dict.get(code)


def exists(code: str):
    """
    Is a factor with this code already in the factor DB?
    Returns True if so, else False.
    """
    return fetch_by_code(code) is not None


def clear_cache():
    global fact_list
    fact_list = None
    global fact_dict
    fact_dict = None


def add(code: str, nm: str):
    """
    Creates a new factor.

    If a factor already has the given code, return FACT_EXISTS.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if exists(code):
        return FACT_EXISTS
    else:
        ret = dbc.insert_doc(db_nm, FACT_COLLECT, {CODE: code, NAME: nm})
        clear_cache()
        return ret


def delete(code: str):
    """
    Deletes a factor.
    If the factor code doesn't exist,
        return FACT_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    if not exists(code):
        return FACT_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, FACT_COLLECT, {CODE: code})
        clear_cache()
        return SUCCESS
