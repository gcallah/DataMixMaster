from common.constants import (  # noqa F401
    END_DATE,
    ERROR,
    START_DATE,
    SUCCESS,
)

from common.api_consts import API_ID

import data_utils.dcommon as cmn

import api_data.api_query as aqry


def extract() -> list:
    return aqry.select({START_DATE: {'$exists': False}})


def update_field(dsrc: dict):
    dsrc[START_DATE] = None  # what ?


def transform(dsrcs: list) -> list:
    return cmn.transform(dsrcs, update_field)


def create_filter(dsrc: dict) -> dict:
    return {API_ID: dsrc[API_ID]}


def create_update(dsrc: dict) -> dict:
    return {START_DATE: dsrc[START_DATE]}


def load(dsrcs: list) -> int:
    return cmn.load(dsrcs,
                    create_filter,
                    create_update,
                    aqry.API_DB,
                    aqry.API_COLLECT)


def main():
    dsrcs = extract()
    cmn.print_data(dsrcs)
    # dsrcs = transform(dsrcs)
    # ret = load(dsrcs)
    # if ret != SUCCESS:
    #     print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
