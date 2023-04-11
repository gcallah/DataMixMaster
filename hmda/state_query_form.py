"""
This is our base class that describes the interface
for all data sources.
Debating whether to put all of the field range functions in here...
"""

import common.form_filler as ff

import datasource.data_repos.state_repo as srepo

import hmda.fld_choices as fldc

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255


HMDA_FORM_FLDS = [
    {
        ff.FLD_NM: fldc.STATE,
        ff.QSTN: 'Please choose a state:',
        ff.CHOICES: srepo.fetch_states(),
    },
    {
        ff.FLD_NM: fldc.YEAR,
        ff.QSTN: 'Please choose a year:',
        ff.CHOICES: fldc.get_choices(fldc.YEAR),
    },
    {
        ff.FLD_NM: fldc.COUNTY,
        ff.QSTN: 'Do you want to view just one county?',
        ff.OPT: True,
    },
    {
        ff.FLD_NM: fldc.LTV,
        ff.QSTN: 'What Loan-To_Value ratios do you want to see?',
        ff.CHOICES: fldc.get_choices(fldc.LTV),
        ff.OPT: True,
    },
    {
        ff.FLD_NM: fldc.LOAN_AMT,
        ff.QSTN: 'What loan amounts do you want to see?',
        ff.CHOICES: fldc.get_choices(fldc.LOAN_AMT),
        ff.OPT: True,
    },
    {
        ff.FLD_NM: fldc.INT_RATE,
        ff.QSTN: 'What interest rates do you want to see?',
        ff.CHOICES: fldc.get_choices(fldc.INT_RATE),
        ff.OPT: True,
    },
]


def get_form():
    return HMDA_FORM_FLDS


def main():
    flds = get_form()
    print(f'{flds=}')


if __name__ == "__main__":
    main()
