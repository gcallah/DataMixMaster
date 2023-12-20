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


def extract() -> list:
    return aqry.select({ACTIVE: True, START_DATE: {'$exists': False}})


def add_date(dsrc: dict):
    print(f'{dsrc[API_ID]=}')
    try:
        dset = crpt.fetch_data([dsrc[API_ID]], '', '', '', '')
        dsrc[START_DATE] = dset.get_first_date()
        return dsrc
    except Exception as e:
        print(f'{e=}')


def transform(dsrcs: list) -> list:
    return cmn.transform(dsrcs, add_date)


def create_filter(dsrc: dict) -> dict:
    return {API_ID: dsrc[API_ID]}


def create_update(dsrc: dict) -> dict:
    return {START_DATE: dsrc.get(START_DATE, '')}  # some fetches failed!


def load(dsrcs: list) -> int:
    return cmn.load(dsrcs,
                    create_filter,
                    create_update,
                    aqry.API_DB,
                    aqry.API_COLLECT)


def main():
    dsrcs = extract()
    # cmn.print_data(dsrcs)
    dsrcs = transform(dsrcs)
    ret = load(dsrcs)
    if ret != SUCCESS:
        print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
