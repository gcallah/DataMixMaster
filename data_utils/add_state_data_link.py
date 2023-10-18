from common.constants import (
    CODE,
    ERROR,
    SUCCESS,
)

import data.db_connect as dbc

import geo_data.state_fields as sfld
import geo_data.state_query as sqry

import data_utils.dcommon as cmn

DSRC_LINK = sfld.DSRC_LINK
LINK_TEXT = f'[{sfld.STATE_DATA}]($ORIGIN/Report?filter_state_code='


def extract() -> list:
    return sqry.fetch_list()


def add_field(state: dict):
    state[DSRC_LINK] = f'{LINK_TEXT}{state[CODE]})'


def transform(states: list) -> list:
    return cmn.transform(states, add_field)


def create_filter(state: dict) -> dict:
    return {CODE: state[CODE]}


def create_update(state: dict) -> dict:
    return {DSRC_LINK: state[DSRC_LINK]}


def load(states: list) -> int:
    return cmn.load(states,
                    create_filter,
                    create_update,
                    sqry.STATE_DB,
                    sqry.STATE_COLLECT)


def main():
    states = extract()
    states = transform(states)
    print(f'{states=}')
    ret = load(states)
    if ret != SUCCESS:
        print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
