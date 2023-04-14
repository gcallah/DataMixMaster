"""
This is our base class that describes the interface
for all data sources.
Debating whether to put all of the field range functions in here...
"""

import common.form_filler as ff

import datasource.data_repos.state_repo as srepo

import hmda.fields as flds

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255


HMDA_FORM_FLDS = [
    {
        ff.FLD_NM: flds.STATE,
        ff.QSTN: 'State:',
        ff.CHOICES: srepo.fetch_states(),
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
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.LOAN_AMT,
        ff.QSTN: 'Loan amount:',
        ff.CHOICES: flds.get_choices(flds.LOAN_AMT),
        ff.OPT: True,
        ff.DEFAULT: ff.ALL,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: flds.INT_RATE,
        ff.QSTN: 'Interest rate:',
        ff.CHOICES: flds.get_choices(flds.INT_RATE),
        ff.OPT: True,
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
    descr = {}
    for fld in HMDA_FORM_FLDS:
        if fld[ff.PARAM_TYPE] == ff.QUERY_STR:
            fld_nm = fld[ff.FLD_NM]
            descr[fld_nm] = fld[ff.QSTN]
            if ff.CHOICES in fld:
                descr[fld_nm] += f'\nChoices: {fld[ff.CHOICES]}'
    return descr


def main():
    # print(get_form())
    print(f'Form Description: {get_form_descr()=}')


if __name__ == "__main__":
    main()
