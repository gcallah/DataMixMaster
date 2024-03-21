import sys
import csv

import backendcore.data.db_connect as dbc

from common.api_consts import STATE_CODE
from backendcore.data.fields import YEAR

import geo_data.state_query as sqry
from geo_data.state_yearly_query import (
    STATE_YR_COLLECT,
    STATE_YR_DB,
)

DATA_LOC = '../raw_data'
EXT = 'csv'
FIRST_YR_COL = 1
BAD_YR_PART = 'Q4_'
STATE_COL = 0
YEAR_COL = 1
DATA_COL = 2
HDR_ROW = 0


db_nm = dbc.setup_connection(STATE_YR_DB)


def extract_data(file_nm, col_hrd_line):
    data = []
    row_num = 0
    with open(file_nm, 'r') as file:
        for row in csv.reader(file):
            if row_num >= col_hrd_line:
                data.append(row)
            row_num += 1
    return data


def clean_year(raw_year):
    year = raw_year.strip()
    year = year.replace(BAD_YR_PART, '')
    return year


def extract_years(col_hdrs):
    years = []
    for col_num, year in enumerate(col_hdrs):
        if col_num >= FIRST_YR_COL:
            years.append(clean_year(year))
    return years


def clean_state(state):
    return state.strip()


def clean_data(data, is_float=True):
    data = data.strip()
    data = data.replace(',', '')
    if is_float:
        return float(data)
    else:
        return int(data)


def valid_year(year):
    return len(year) == 4 and year.isnumeric()


def transform_data(data):
    """
    We want rows of [state, year, data].
    """
    tdata = []
    col_hdrs = data[HDR_ROW]
    years = extract_years(col_hdrs)
    print(f'{years=}')
    del data[HDR_ROW]
    for state_data in data:
        state = clean_state(state_data[STATE_COL])
        del state_data[STATE_COL]
        for i, data in enumerate(state_data):
            if data:
                data = clean_data(data)
            else:
                continue
            year = years[i]
            if not valid_year(year):
                continue
            new_rec = [state, years[i], data]
            tdata.append(new_rec)
    return tdata


def create_filters(doc):
    return {STATE_CODE: doc[STATE_COL], YEAR: doc[YEAR_COL]}


def create_updates(doc, data_name):
    return {
               STATE_CODE: doc[STATE_COL],
               YEAR: doc[YEAR_COL],
               data_name: doc[DATA_COL]
    }


def load_data(data, data_name):
    global db_nm
    for doc in data:
        if sqry.exists(doc[STATE_COL]):
            filters = create_filters(doc)
            updates = create_updates(doc, data_name)
            print(f'Going to upsert {doc} using {filters=} and {updates=}')
            dbc.upsert_doc(db_nm, STATE_YR_COLLECT, filters, updates)


def print_data(data):
    for row in data:
        print(row)


def main():
    if len(sys.argv) < 3:
        print('Must pass file to import and col header line.')
        exit(1)
    data_name = sys.argv[1]
    imp_file = f'{DATA_LOC}/{data_name}.{EXT}'
    col_hrd_line = int(sys.argv[2])
    print(f'Going to process {imp_file}')
    data = extract_data(imp_file, col_hrd_line)
    print_data(data)
    data = transform_data(data)
    print_data(data)
    load_data(data, data_name)


if __name__ == '__main__':
    main()
