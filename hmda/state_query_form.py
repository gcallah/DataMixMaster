"""
This is our base class that describes the interface
for all data sources.
"""

import common.form_filler as ff

import datasource.data_repos.state_repo as srepo

import hmda.ltv_ranges as ltv

# guide number for front end forms:
NAME_LEN = 80
DESCR_LEN = 255

# For now, let's match the HMDA field names.
STATE = 'state_code'
LTV = 'loan_to_value_ratio'


HMDA_FORM_FLDS = [
    {
        ff.FLD_NM: STATE,
        ff.QSTN: 'Please choose a state:',
        ff.CHOICES: srepo.fetch_states(),
    },
    {
        ff.FLD_NM: LTV,
        ff.QSTN: 'What Loan-To_Value ratio do you want to see?',
        ff.CHOICES: ltv.get_ltv_ranges(),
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
