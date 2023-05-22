"""
Calculate income / AMI for one state and one year.
"""
import sys

import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import ami.ami_query as aqry

import hmda.flds_interface as fldsi
import hmda.flds_descrs as fldsd

MAND_ARGS = 2
USAGE = 'calc_inc_over_ami [state] [year]'
STATE_ARG = 1
YEAR_ARG = 2
YEAR_LEN = 4

INCOME_MULT = 1000


def get_income(rec):
    return rec[fldsd.INCOME]


def get_fips(rec):
    return rec[fldsd.COUNTY]


def get_ami(year, fips):
    print(f'getting ami')
    return aqry.get_ami(year, str(fips))


def inc_filter(income):
    return {'fldsd.INCOME': income}


def calc(year: int, state: str):
    """
    Calcs income / AMI for all HMDA data.
    """
    db_nm = dbc.setup_connection(dbc.HMDA_DB)
    recs = dbc.select_cursor(db_nm, state,
                             filters={fldsd.YEAR: year})
    print(f'{recs=}')
    i = 0
    for rec in recs:
        i += 1
        income = get_income(rec) * INCOME_MULT
        print(f'{income=}')
        ami = get_ami(year, get_fips(rec))
        print(f'{ami=}')
        inc_ami = income / ami
        print(f'{inc_ami=}')
        update_fld(db_nm, state, filters, INC_DIV_AMI, inc_ami)
        if i > 10:
            break


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    assert srepo.state_exists(state)
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)
    calc(year, state)


if __name__ == '__main__':
    main()
