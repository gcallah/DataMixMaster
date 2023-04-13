"""
fields.py: manages HMDA fields.
"""

# Let's match the HMDA field names.
YEAR = 'activity_year'
STATE = 'state_code'
LTV = 'loan_to_value_ratio'
LOAN_AMT = 'loan_amount'
INT_RATE = 'interest_rate'
COUNTY = 'county_code'
PROD_TYPE = 'derived_loan_product_type'
PURPOSE = 'loan_purpose'
RACE = 'derived_race'
ACTION = 'action_taken'
PURCH_TYPE = 'purchaser_type'

FLD_CHOICES = {
    PURCH_TYPE: {
        '0': 'Not applicable',
        '1': 'Fannie Mae',
        '2': 'Ginnie Mae',
        '3': 'Freddie Mac',
        '4': 'Farmer Mac',
        '5': 'Private securitizer',
        '6': 'Commercial bank, savings bank, or savings association',
        '71': 'Credit union, mortgage company, or finance company',
        '72': 'Life insurance company',
        '8': 'Affiliate institution',
        '9': 'Other type of purchaser',
    },
    ACTION: {
        '1': 'Loan originated',
        '2': 'Application approved but not accepted',
        '3': 'Application denied',
        '4': 'Application withdrawn by applicant',
        '5': 'File closed for incompleteness',
        '6': 'Purchased loan',
        '7': 'Preapproval request denied',
        '8': 'Preapproval request approved but not accepted',
    },
    RACE: {
        'AI': 'American Indian or Alaska Native',
        'AS': 'Asian',
        'BL': 'Black or African American',
        'PI': 'Native Hawaiian or Other Pacific Islander',
        'WH': 'White',
        '2M': '2 or more minority races',
        'JO': 'Joint',
        'FF': 'Free Form Text Only',
        'NA': 'Race Not Available',
    },
    PURPOSE: {
        '1': 'Home purchase',
        '2': 'Home improvement',
        '31': 'Refinancing',
        '32': 'Cash-out refinancing',
        '4': 'Other purpose',
        '5': 'Not applicable',
    },
    PROD_TYPE: {
        'CFL': 'Conventional:First Lien',
        'FFL': 'FHA:First Lien',
        'VFL': 'VA:First Lien',
        'FRFL': 'FSA/RHS:First Lien',
        'CSL': 'Conventional:Subordinate Lien',
        'FSL': 'FHA:Subordinate Lien',
        'VSL': 'VA:Subordinate Lien',
        'FRSL': 'FSA/RHS:Subordinate Lien',
    },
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
        2018: '2018',
        2019: '2019',
        2020: '2020',
        2021: '2021',
        # 2022: '2022',  # not available yet!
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
