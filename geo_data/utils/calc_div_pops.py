"""
Read county populations and areas per state into our DB.
"""
import data.db_connect as dbc

from geo_data.consts import POP2020
import geo_data.division_query as dqry
from geo_data.state_fields import DIVISION
import geo_data.state_query as sqry

USAGE = 'calc_div_pops.py'


def get_divs():
    return dqry.fetch_divisions_as_dict()


def get_states():
    return sqry.fetch_states_as_dict()


def calc_div_pops(divs: dict, states: dict):
    div_pops = {}
    for div in divs:
        div_pops[div] = 0
    for state in states:
        state_div = states[state][DIVISION]
        # print(f'{state}: {state_div=}')
        state_pop = states[state][POP2020]
        # print(f'{state_pop=}')
        div_pops[state_div] += state_pop
    return div_pops


def update_div_pops(div_pops: dict):
    for div in div_pops:
        dbc.update_fld(dqry.DIV_DB, dqry.DIV_COLLECT,
                       {dqry.DIV_CODE: div},
                       POP2020, div_pops[div])


def main():
    divs = get_divs()
    # print(f'******\n{divs=}\n\n')
    states = get_states()
    # print(f'******\n{states=}')
    div_pops = calc_div_pops(divs, states)
    print(f'{div_pops=}')
    update_div_pops(div_pops)


if __name__ == '__main__':
    main()
