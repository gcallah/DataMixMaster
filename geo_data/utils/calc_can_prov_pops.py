"""
Read province populations into our DB regions.
"""
import backendcore.data.db_connect as dbc

import geo_data.can_region_query as crqry
from geo_data.can_prov_fields import (
    POP2022,
    REGION,
)
import geo_data.can_prov_query as cpqry

USAGE = 'calc_can_reg_pops.py'


def get_regs():
    return crqry.fetch_dict()


def get_provs():
    return cpqry.fetch_dict()


def calc_reg_pops(regs: dict, provs: dict):
    reg_pops = {}
    for reg in regs:
        reg_pops[reg] = 0
    for prov in provs:
        prov_reg = provs[prov][REGION]
        prov_pop = provs[prov][POP2022]
        print(f'{prov}: {prov_pop=}')
        reg_pops[prov_reg] += prov_pop
        print(f'{prov_reg}: {reg_pops[prov_reg]}')
    return reg_pops


def update_reg_pops(reg_pops: dict):
    for reg in reg_pops:
        dbc.update_fld(crqry.REGION_DB, crqry.REGION_COLLECT,
                       {crqry.REGION_CODE: reg},
                       POP2022, reg_pops[reg])


def main():
    regs = get_regs()
    provs = get_provs()
    reg_pops = calc_reg_pops(regs, provs)
    update_reg_pops(reg_pops)


if __name__ == '__main__':
    main()
