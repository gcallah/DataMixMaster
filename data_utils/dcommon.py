"""
Shared functions for python data utils.
"""
from common.constants import (
    ERROR,
    SUCCESS,
)

import data.db_connect as dbc


def transform(data, tfunc):
    for rec in data:
        tfunc(rec)
    return data


def load(recs: list, fltr_func, update_func, db, collect) -> int:
    for rec in recs:
        fltr = fltr_func(rec)
        update = update_func(rec)
        ret = dbc.update_doc(db, collect, fltr, update)
        if not ret:
            return ERROR
    return SUCCESS
