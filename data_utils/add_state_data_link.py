from common.constants import (
    CODE,
    # ERROR,
    SUCCESS,
)

import data.db_connect as dbc

import geo_data.state_query as sqry

DSRC_LINK = 'datasources'
LINK_TEXT = '[State Data]($ORIGIN/Report?filter_state_code='


def extract() -> list:
    return sqry.fetch_list()


def add_field(state: dict):
    state[DSRC_LINK] = f'{LINK_TEXT}{state[CODE]}'


def transform(states: list) -> list:
    for state in states:
        add_field(state)
    return states


def create_filter(state: dict) -> dict:
    return {CODE: state[CODE]}


def create_update(state: dict) -> dict:
    return {DSRC_LINK: state[DSRC_LINK]}


def load(states: list) -> int:
    for state in states:
        fltr = create_filter(state)
        update = create_update(state)
        print(f'Going to update {state[CODE]} with {fltr=} and {update=}')
    return SUCCESS


def main():
    states = extract()
    states = transform(states)
    print(f'{states=}')
    ret = load(states)
    if ret != SUCCESS:
        print(f'Error: {ret=}')


if __name__ == '__main__':
    main()
