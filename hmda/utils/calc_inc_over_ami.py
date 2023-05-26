"""
Calculate income / AMI for one state and one year.
"""
import sys

import data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import ami.ami_query as aqry

import hmda.flds_descrs as fldsd

MAND_ARGS = 2
USAGE = 'calc_inc_over_ami [state] [year]'
STATE_ARG = 1
YEAR_ARG = 2
YEAR_LEN = 4
COUNTY_ARG = 3
FIPS_LEN = 5

INCOME_MULT = 1000
INC_DIV_AMI_DIGITS = 3


def get_income(rec):
    return rec[fldsd.INCOME]


def get_fips(rec):
    fips = str(rec[fldsd.COUNTY])
    while len(fips) < FIPS_LEN:
        fips = '0' + fips
    return fips


def get_ami(year, fips):
    return aqry.get_ami(year, fips)


def get_filters(year, fips, income):
    if isinstance(income, int):
        income = income // INCOME_MULT
    return {
        fldsd.YEAR: year,
        fldsd.COUNTY: fips,
        fldsd.INCOME: income
    }


def get_ami_filter():
    return dbc.create_exists_filter(fldsd.INC_DIV_AMI,
                                    predicate=False)


incomes_processed = {}


def calc(year: int, state: str, county: str = None):
    """
    Calcs income / AMI for all HMDA data.
    """
    db_nm = dbc.setup_connection(dbc.HMDA_DB)
    print(f'{db_nm=}')
    filters = {fldsd.YEAR: year}  # | get_ami_filter()
    print(f'{county=}')
    if county is not None:
        filters = filters | {fldsd.COUNTY: county}
    print(f'{filters=}')
    recs = dbc.select(db_nm, state, filters=filters)
    i = 0
    for rec in recs:
        print('.', end='')
        fips = get_fips(rec)
        income = get_income(rec)
        if (fips, income) in incomes_processed:
            print('Continuing due to income processed')
            continue
        else:
            incomes_processed[(fips, income)] = 1
        print(f'{fips=}')
        ami = get_ami(year, fips)
        print(f'{ami=}')
        if ami and isinstance(income, (int, float)):
            income *= INCOME_MULT
            if income <= 0:
                continue
            inc_ami = round(income / ami, INC_DIV_AMI_DIGITS)
            # print(f'{inc_ami=}')
            try:
                filters = get_filters(year, fips, income)
                dbc.update_fld_for_many(db_nm, state, filters,
                                        fldsd.INC_DIV_AMI, inc_ami)
                i += 1
            except ValueError:
                print(f'Saw fips of {fips=}')
    print(f'Updated {i} records')


def main():
    if len(sys.argv) < MAND_ARGS + 1:
        print(USAGE)
        exit(1)
    state = sys.argv[STATE_ARG]
    print(f'Running AMI calcs for {state=}')
    assert srepo.state_exists(state)
    year = sys.argv[YEAR_ARG]
    assert len(year) == YEAR_LEN
    year = int(year)
    county = None
    if len(sys.argv) > MAND_ARGS + 1:
        county = sys.argv[COUNTY_ARG]
    print(f'{county=}')
    calc(year, state, county)


if __name__ == '__main__':
    main()
