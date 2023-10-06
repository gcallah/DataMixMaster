import csv

import data.db_connect as dbc

from common.api_consts import STATE_CODE
from common.fields import YEAR

from geo_data.state_query import (
    get_code_from_nm,
    STATE_DB,
)

from geo_data.state_yearly_query import (
    STATE_YR_COLLECT,
)

csv_file = 'raw_data/PrincipalBalance.csv'
SUCCESS = 0
FIRST_DATA_ROW = 3
STATE_COL = 0

BALANCE = 'balance'
AGENCY = 'agency'
AGENCIES = ['FHL', 'FNM', 'GNM']
YEARS = ['2020', '2021', '2022', '2023']
AGENCY_POS = {
    'FHL': 1,
    'FNM': 1 + len(YEARS),
    'GNM': 1 + len(YEARS) * 2,
}

db_nm = dbc.setup_connection(STATE_DB)


def extract(fl_nm: str) -> list:
    data = []
    row_num = 0
    with open(fl_nm, 'r') as file:
        for row in csv.reader(file):
            if row_num >= FIRST_DATA_ROW:
                data.append(row)
            row_num += 1
    return data


def fix_balance(balance: str) -> int:
    balance = balance.strip()
    balance = balance.replace(',', '')
    return int(balance)


def fix_state(state_nm: str) -> str:
    return get_code_from_nm(state_nm)


def get_balance_fld_nm(agency: str) -> str:
    return agency + '_' + BALANCE


def transform(data: list) -> list:
    tdata = []
    for row in data:
        state_nm = row[STATE_COL]
        state_code = fix_state(state_nm)
        if state_code is None:
            continue
        for i, year in enumerate(YEARS):
            for agency in AGENCIES:
                trow = {
                    STATE_CODE: state_code,
                    YEAR: year,
                }
                balance = row[AGENCY_POS[agency] + i]
                trow[get_balance_fld_nm(agency)] = fix_balance(balance)
                tdata.append(trow)
    return tdata


def create_filters(doc):
    return {STATE_CODE: doc[STATE_CODE], YEAR: doc[YEAR]}


NOT_THE_DATA_COL = [STATE_CODE, YEAR]


def create_updates(doc):
    data_col = None
    for col_nm in doc:
        if col_nm not in NOT_THE_DATA_COL:
            data_col = col_nm
            break
    if data_col:
        return { data_col: doc[data_col] }
    else:
        raise Exception('No data col found')


def load(data):
    global db_nm
    for doc in data:
        filters = create_filters(doc)
        updates = create_updates(doc)
        print(f'Going to upsert {doc} into {db_nm};{STATE_YR_COLLECT} using {filters=} and {updates=}')
        ret = dbc.upsert_doc(db_nm, STATE_YR_COLLECT, filters, updates)
        print(f'{ret=}')


def main():
    data = extract(csv_file)
    data = transform(data)
    if load(data) == SUCCESS:
        print('Data loaded successfully.')
        # for row in data:
        #     print(f'{row=}')


if __name__ == '__main__':
    main()
