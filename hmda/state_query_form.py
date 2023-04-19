"""
This module provides the HMDA state query form.
"""

import common.form_filler as ff

import datasource.data_repos.state_repo as srepo

import hmda.fields as flds

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255


def get_states():
    """
    In case the HDMA list ever differs from the standard state list:
    """
    return srepo.fetch_states()


HMDA_FORM_FLDS = [
    {
        ff.FLD_NM: flds.STATE,
        ff.QSTN: 'State:',
        ff.CHOICES: get_states(),
        ff.PARAM_TYPE: ff.PATH,
    },
    {
        ff.FLD_NM: flds.YEAR,
        ff.QSTN: 'Year:',
        ff.CHOICES: flds.get_choices(flds.YEAR),
        ff.PARAM_TYPE: ff.PATH,
    },
    # {
    #     ff.FLD_NM: flds.COUNTY,
    #     ff.QSTN: 'County:',
    #     ff.OPT: True,
    # },
    {
        ff.FLD_NM: flds.LTV,
        ff.QSTN: 'Loan-To-Value ratio:',
        ff.CHOICES: flds.get_choices(flds.LTV),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.LOAN_AMT,
        ff.QSTN: 'Loan amount:',
        ff.CHOICES: flds.get_choices(flds.LOAN_AMT),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.INT_RATE,
        ff.QSTN: 'Interest rate:',
        ff.CHOICES: flds.get_choices(flds.INT_RATE),
        ff.OPT: True,
        ff.RANGE: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.PROD_TYPE,
        ff.QSTN: 'Loan type:',
        ff.CHOICES: flds.get_choices(flds.PROD_TYPE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.PURPOSE,
        ff.QSTN: 'Loan purpose:',
        ff.CHOICES: flds.get_choices(flds.PURPOSE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.PURCH_TYPE,
        ff.QSTN: 'Loan purchaser:',
        ff.CHOICES: flds.get_choices(flds.PURCH_TYPE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.ACTION,
        ff.QSTN: 'Action taken:',
        ff.CHOICES: flds.get_choices(flds.ACTION),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.RACE,
        ff.QSTN: 'Race of borrower:',
        ff.CHOICES: flds.get_choices(flds.RACE),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


def get_form():
    return HMDA_FORM_FLDS


def get_form_descr():
    return ff.get_form_descr(HMDA_FORM_FLDS)


def get_fld_names():
    return ff.get_fld_names(HMDA_FORM_FLDS)


def get_query_fld_names():
    return ff.get_query_fld_names(HMDA_FORM_FLDS)


def main():
    print(f'Form Description: {get_form_descr()=}')


if __name__ == "__main__":
    main()
