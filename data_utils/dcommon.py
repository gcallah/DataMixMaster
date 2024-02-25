"""
Shared functions for python data utils.
"""
import csv
import pprint

from common.constants import (
    ERROR,
    SUCCESS,
)

import backendcore.data.db_connect as dbc


def print_data(data: list):
    pp = pprint.PrettyPrinter(indent=4)
    for rec in data:
        print('*' * 16)
        pp.pprint(rec)


def fix_int_col(val: str) -> int:
    fixed_val = val.strip()
    fixed_val = fixed_val.replace(',', '')
    return int(fixed_val)


def extract_csv(fl_nm: str, first_data_row: int) -> list:
    data = []
    row_num = 0
    with open(fl_nm, 'r') as file:
        for row in csv.reader(file):
            if row_num >= first_data_row:
                data.append(row)
            row_num += 1
    return data


def transform(data, tfunc) -> list:
    tdata = []
    # i = 0
    for rec in data:
        trec = tfunc(rec)
        if trec:
            tdata.append(tfunc(rec))
        # if i > 3:
        #     break
        # i += 1
    return tdata


def load(recs: list, fltr_func, update_func, db, collect) -> int:
    for rec in recs:
        fltr = fltr_func(rec)
        update = update_func(rec)
        ret = dbc.update_doc(db, collect, fltr, update)
        if not ret:
            return ERROR
    return SUCCESS
