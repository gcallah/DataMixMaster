import data.db_connect as dbc

import api_data.api_query as aqry

from common.constants import NAME

from datasource.sources.wbank_source import INDICATOR

FLD_TO_CLEAN = 'descr'  # different each run
BAD_PAT = ' (from The World Bank)'
# BAD_PAT2 = '  '
GOOD_PAT = ''

db_nm = None


def connect():
    global db_nm
    db_nm = dbc.setup_connection(dbc.API_DB)


def create_filter():
    """
    This one you fill in "by hand."
    """
    return {INDICATOR: 'EN.ATM.CO2E.PC'}


def fetch_data() -> list:
    global db_nm
    if not db_nm:
        connect()
    filters = create_filter()
    print(f'{filters=}')
    return dbc.select(db_nm, aqry.API_COLLECT, filters=filters)


def clean_func(rec):
    """
    This one you fill in "by hand."
    """
    rec[FLD_TO_CLEAN] = rec[FLD_TO_CLEAN].replace(BAD_PAT, GOOD_PAT)
    return rec


def clean_data(recs):
    for rec in recs:
        clean_func(rec)
    return recs


def store_data(recs):
    for rec in recs:
        print(f'Going to update API_ID: {rec[aqry.API_ID]}')
        dbc.update_fld(db_nm, aqry.API_COLLECT,
                       {aqry.API_ID: rec[aqry.API_ID]},
                        FLD_TO_CLEAN, rec[FLD_TO_CLEAN])


def main():
    global db_nm
    connect()
    print(f'Cleaning data using: {db_nm}')
    input('If this is correct, press any key to continue, or ctrl-c to exit.')
    recs = fetch_data()
    recs = clean_data(recs)
    for rec in recs:
        print(f'{rec[FLD_TO_CLEAN]=}')
    input('Press any key to continue')
    store_data(recs)


if __name__ == '__main__':
    main()
