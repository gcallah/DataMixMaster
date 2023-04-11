"""
fld_choices.py: manages HMDA field choices.
"""

# For now, let's match the HMDA field names.
YEAR = 'activity_year'
STATE = 'state_code'
LTV = 'loan_to_value_ratio'
LOAN_AMT = 'loan_amount'
INT_RATE = 'interest_rate'
COUNTY = 'county_code'

FLD_CHOICES = {
    LTV: {
        0: 'Under 50%',
        50: '50% to 70%',
        70: '70% to 90%',
        90: '90% to 100%',
        100: 'Over 100%',
    },
    LOAN_AMT: {
        0: 'Under $100,000',
        100000: '$100,000 - $200,000',
        200000: '$200,000 - $300,000',
        300000: '$300,000 - $400,000',
        400000: '$400,000 - $500,000',
        500000: 'Over $500,000',
    },
    YEAR: {
        2017: '2017',
        2018: '2018',
        2019: '2019',
        2020: '2020',
        2021: '2021',
        2022: '2022',
    },
    INT_RATE: {
        0: '0% - 1%',
        1: '1% - 2%',
        2: '2% - 3%',
        3: '3% - 4%',
        4: '4% - 5%',
        5: '5% - 6%',
        6: 'Greater than 6%',
    },
}


def get_choices(fld: str) -> dict:
    return FLD_CHOICES[fld]


def is_valid_choice(fld, choice) -> bool:
    return choice in get_choices(fld)
