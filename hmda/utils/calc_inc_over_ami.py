"""
Calculate income / AMI for one state and one year.
"""
import sys
from time import sleep

import backendcore.data.db_connect as dbc

import datasource.data_repos.state_repo as srepo

import ami.ami_query as aqry

import geo_data.county_query as cqry

import hmda.flds_descrs as fldsd

MAND_ARGS = 2
USAGE = 'calc_inc_over_ami.py [state] [year]'
STATE_ARG = 1
YEAR_ARG = 2
YEAR_LEN = 4
# COUNTY_ARG = 3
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


CHAR_CHOICES = ['|', '/', '-', '\\', ]


def calc(year: int, state: str, county: str = None):
    """
    Calcs income / AMI for all HMDA data.
    """
    incomes_processed = {}
    db_nm = dbc.setup_connection(dbc.HMDA_DB)
    filters = {fldsd.YEAR: year} | get_ami_filter()
    filters = filters | {fldsd.COUNTY: county}
    filters = filters | {fldsd.INCOME: {'$ne': 'NA'}}
    fips = county
    ami = get_ami(year, fips)
    print(f'{ami=}')
    if not ami:
        print(f'No AMI for {year=}, {state=}, {county=}')
        exit(1)
    recs = dbc.select(db_nm, state, filters=filters)
    i = 0
    for rec in recs:
        print(CHAR_CHOICES[i % len(CHAR_CHOICES)], end='\r')
        income = get_income(rec)
        if (income) in incomes_processed:
            continue
        else:
            incomes_processed[income] = 1
        if ami and isinstance(income, (int, float)):
            income *= INCOME_MULT
            if income <= 0:
                continue
            inc_ami = round(income / ami, INC_DIV_AMI_DIGITS)
            try:
                filters = get_filters(year, fips, income)
                dbc.update_fld_for_many(db_nm, state, filters,
                                        fldsd.INC_DIV_AMI, inc_ami)
                i += 1
            except ValueError:
                print(f'Saw fips of {fips=}')
    print(f'\nUpdated {i} incomes.')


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
    counties = cqry.get_state_fips_list(state)
    for fips in counties:
        print(f'{state=}, {year=}, {fips=}')
        calc(year, state, fips)
        sleep(10)


if __name__ == '__main__':
    main()


#    counties = [
#        '12105',
#        '12107',
#        '12109',
#        '12111',
#        '12113',
#        '12115',
#        '12117',
#        '12119',
#        '12121',
#        '12123',
#        '12125',
#        '12127',
#        '12129',
#        '12131',
#        '12133',
#    ]
