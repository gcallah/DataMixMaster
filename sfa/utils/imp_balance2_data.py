"""
A second script import Recursion data.
"""
import csv

import data.db_connect as dbc

import data_utils.dcommon as cutl

from common.api_consts import STATE_CODE
from common.fields import YEAR

from geo_data.state_yearly_fields import (
    FHL_RES_BALANCE,
    FNM_RES_BALANCE,
    GNM_RES_BALANCE,
    FHL_MULTI_BALANCE,
    FNM_MULTI_BALANCE,
    GNM_MULTI_BALANCE,
)

from geo_data.state_query import (
    get_code_from_nm,
    STATE_DB,
)

from geo_data.state_yearly_query import (
    STATE_YR_COLLECT,
)

CSV_FILE = '../raw_data/RecursionData2.csv'

SUCCESS = 0
DATA_YEAR = '2023'

FIRST_DATA_ROW = 5
STATE_COL = 0

COL_NAMES = {
    STATE_COL: STATE_CODE,
    # residential balances:
    2: FHL_RES_BALANCE,
    3: FNM_RES_BALANCE,
    4: GNM_RES_BALANCE,
    # multi-family balances:
    9: FHL_MULTI_BALANCE,
    10: FNM_MULTI_BALANCE,
    11: GNM_MULTI_BALANCE,
}

# db_nm = dbc.setup_connection(STATE_DB)


def transform_rec(rec):
    if not rec[STATE_COL]:
        return None  # skip blank state values
    trec = {YEAR: DATA_YEAR}
    for i, col_nm in COL_NAMES.items():
        trec[col_nm] = rec[i]
        if i != STATE_COL:
            trec[col_nm] = cutl.fix_int_col(trec[col_nm])
    return trec


def load():
    pass


def main():
    data = cutl.extract_csv(CSV_FILE, FIRST_DATA_ROW)
    cutl.print_data(data)
    tdata = cutl.transform(data, transform_rec)
    cutl.print_data(tdata)
    load()


if __name__ == '__main__':
    main()
