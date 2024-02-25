"""
A second script import Recursion data.
"""
import csv

import backendcore.data.db_connect as dbc

import data_utils.dcommon as cmn

from common.api_consts import STATE_CODE
from backendcore.data.fields import YEAR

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

FIRST_DATA_ROW = 4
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

db_nm = dbc.setup_connection(STATE_DB)


def transform_rec(rec):
    if not rec[STATE_COL]:
        return None  # skip blank state values
    trec = {YEAR: DATA_YEAR}
    for i, col_nm in COL_NAMES.items():
        trec[col_nm] = rec[i]
        if i != STATE_COL:
            trec[col_nm] = cmn.fix_int_col(trec[col_nm])
    return trec


def create_filter(state_year: dict) -> dict:
    return {
               STATE_CODE: state_year[STATE_CODE],
               YEAR: state_year[YEAR],
    }


def create_update(state_year: dict) -> dict:
    return {
        FHL_RES_BALANCE: state_year[FHL_RES_BALANCE],
        FNM_RES_BALANCE: state_year[FNM_RES_BALANCE],
        GNM_RES_BALANCE: state_year[GNM_RES_BALANCE],
        FHL_MULTI_BALANCE: state_year[FHL_MULTI_BALANCE],
        FNM_MULTI_BALANCE: state_year[FNM_MULTI_BALANCE],
        GNM_MULTI_BALANCE: state_year[GNM_MULTI_BALANCE],
    }


def load(tdata):
    cmn.load(tdata, create_filter, create_update, db_nm, STATE_YR_COLLECT)


def main():
    data = cmn.extract_csv(CSV_FILE, FIRST_DATA_ROW)
    cmn.print_data(data)
    tdata = cmn.transform(data, transform_rec)
    cmn.print_data(tdata)
    load(tdata)


if __name__ == '__main__':
    main()
