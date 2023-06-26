"""
Read county populations and areas per state into our DB.
"""
import data.db_connect as dbc

from geo_data.consts import POP2020
import geo_data.division_query as dqry
from geo_data.division_fields import REGION
from geo_data.region_fields import REGION_CODE
import geo_data.region_query as rqry

USAGE = 'calc_reg_pops.py'


def get_divs():
    return dqry.fetch_divisions_as_dict()


def get_regs():
    return rqry.fetch_regions_as_dict()


def calc_reg_pops(regs: dict, divs: dict):
    reg_pops = {}
    for reg in regs:
        reg_pops[reg] = 0
    for div in divs:
        div_reg = divs[div][REGION]
        # print(f'{div}: {div_reg=}')
        div_pop = divs[div][POP2020]
        # print(f'{div_pop=}')
        reg_pops[div_reg] += div_pop
    return reg_pops


def update_reg_pops(reg_pops: dict):
    pass
    for reg in reg_pops:
        dbc.update_fld(rqry.REGION_DB, rqry.REGION_COLLECT,
                       {REGION_CODE: reg},
                       POP2020, reg_pops[reg])


def main():
    divs = get_divs()
    print(f'******\n{divs=}\n\n')
    regs = get_regs()
    print(f'******\n{regs=}')
    reg_pops = calc_reg_pops(regs, divs)
    print(f'{reg_pops=}')
    update_reg_pops(reg_pops)


if __name__ == '__main__':
    main()
