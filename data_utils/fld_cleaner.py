import backendcore.data.db_connect as dbc

import api_data.api_query as aqry

from common.constants import NAME, START_DATE, END_DATE, CREATE_DATE

from common.api_consts import API_ID

from datasource.sources.wbank_source import INDICATOR

DB = dbc.API_DB
COLLECT = aqry.API_COLLECT
FLD_TO_CLEAN = CREATE_DATE  # the field we want to update
BAD_PAT = '/'
# BAD_PAT2 = '  '
GOOD_PAT = '-'
NUM_RECS_TO_DISP = 40

db_nm = None


def connect():
    global db_nm
    db_nm = dbc.setup_connection(DB)


def create_filter():
    return {FLD_TO_CLEAN: {"$regex": BAD_PAT}}


def extract() -> list:
    global db_nm
    if not db_nm:
        connect()
    filters = create_filter()
    print(f'{filters=}')
    return dbc.select(db_nm, COLLECT, filters=filters)


def clean_func(rec):
    rec[FLD_TO_CLEAN] = rec[FLD_TO_CLEAN].replace(BAD_PAT, GOOD_PAT)
    return rec


def transform(recs):
    for rec in recs:
        clean_func(rec)
    return recs


def load(recs):
    for count, rec in enumerate(recs):
        dbc.update_fld(db_nm, COLLECT,
                       {aqry.API_ID: rec[aqry.API_ID]},
                        FLD_TO_CLEAN, rec[FLD_TO_CLEAN])
    print(f'Updated {count} records')


def main():
    global db_nm
    connect()
    print(f'Cleaning {FLD_TO_CLEAN} in {db_nm}.{COLLECT}')
    input('If this is correct, press any key to continue, or ctrl-c to exit.')
    recs = extract()
    recs = transform(recs)
    print(f'Showing the first {NUM_RECS_TO_DISP} transformed records.')
    for count, rec in enumerate(recs):
        print(f'{rec[FLD_TO_CLEAN]=}')
        if count >= NUM_RECS_TO_DISP:
            break
    input('Press any key to continue')
    load(recs)


if __name__ == '__main__':
    main()
