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
USAGE = 'calc_inc_over_ami [year] [state]'
STATE_ARG = 1
YEAR_ARG = 2
YEAR_LEN = 4

INCOME_MULT = 1000
INC_DIV_AMI_DIGITS = 3


def get_income(rec):
    return rec[fldsd.INCOME]


def get_fips(rec):
    return rec[fldsd.COUNTY]


def get_ami(year, fips):
    return aqry.get_ami(year, str(fips))


def get_filters(year, fips, income):
    if isinstance(income, int):
        income = income // INCOME_MULT
    return {
        fldsd.YEAR: year,
        fldsd.COUNTY: int(fips),
        fldsd.INCOME: income
    }


incomes_processed = {}


def calc(year: int, state: str):
    """
    Calcs income / AMI for all HMDA data.
    """
    db_nm = dbc.setup_connection(dbc.HMDA_DB)
    recs = dbc.select(db_nm, state,
                      filters={fldsd.YEAR: year})
    i = 0
    for rec in recs:
        i += 1
        income = get_income(rec)
        if income in incomes_processed:
            continue
        else:
            incomes_processed[income] = 1
        fips = get_fips(rec)
        ami = get_ami(year, fips)
        if ami and isinstance(income, (int, float)):
            income *= INCOME_MULT
            inc_ami = round(income / ami, INC_DIV_AMI_DIGITS)
        else:
            inc_ami = 0
        try:
            filters = get_filters(year, fips, income)
            # print(f'{filters=}')
            dbc.update_fld_for_many(db_nm, state, filters,
                                    fldsd.INC_DIV_AMI, inc_ami)
            print('.', end='')
            # if i > 100:
            #     break
        except ValueError:
            print(f'Saw fips of {fips=}')
    print(f'Processed {i} records')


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
