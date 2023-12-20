import sys
import time

from common.constants import (  # noqa F401
    END_DATE,
    ERROR,
    START_DATE,
    SUCCESS,
)

from common.api_consts import (
    ACTIVE,
    API_ID,
)

import data_utils.dcommon as cmn

import api_data.api_query as aqry

import report.create_report as crpt

which_date = START_DATE


def extract() -> list:
    return aqry.select({ACTIVE: True, START_DATE: {'$exists': False}})


def add_date(dsrc: dict):
    print(f'{dsrc[API_ID]=}')
    try:
        time.sleep(.4)  # to avoid get rate limited by sources
        dset = crpt.fetch_data([dsrc[API_ID]], '', '', '', '')
        if which_date == START_DATE:
            dsrc[START_DATE] = dset.get_first_date()
        else:
            dsrc[END_DATE] = dset.get_last_date()
        return dsrc
    except Exception as e:
        print(f'{e=}')


def transform(dsrcs: list) -> list:
    return cmn.transform(dsrcs, add_date)


def create_filter(dsrc: dict) -> dict:
    return {API_ID: dsrc[API_ID]}


def create_update(dsrc: dict) -> dict:
    return {which_date: dsrc.get(which_date, '')}  # some fetches failed!


def load(dsrcs: list) -> int:
    return cmn.load(dsrcs,
                    create_filter,
                    create_update,
                    aqry.API_DB,
                    aqry.API_COLLECT)


def main():
    global which_date
    if len(sys.argv) < 2:
        which_date == START_DATE
    else:
        which_date == sys.argv[1]
    dsrcs = extract()
    # cmn.print_data(dsrcs)
    dsrcs = transform(dsrcs)
    ret = load(dsrcs)
    if ret != SUCCESS:
        print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
