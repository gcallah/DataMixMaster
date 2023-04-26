"""
fields.py: manages HMDA fields.
"""
from copy import deepcopy

from common.form_filler import CHOICES

from data.db_connect import MAX_DB_INT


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

# field characteristics:
DISP_NAME = 'display_name'
LTV_DISP_NAME = 'LTV Ratio'  # To test get_disp_name()
DESCR = 'description'
LOW_VAL = 'low_value'
HI_VAL = 'high_value'

TEST_RACE = 'Asian'

LTV_0_DESCR = 'Under 50%'


FIELDS = {
    PURCH_TYPE: {
        DISP_NAME: 'Purchase Type',
        CHOICES: {
            0: {DESCR: 'Not applicable', },
            1: {DESCR: 'Fannie Mae', },
            2: {DESCR: 'Ginnie Mae', },
            3: {DESCR: 'Freddie Mac', },
            4: {DESCR: 'Farmer Mac', },
            5: {DESCR: 'Private securitizer', },
            6: {
                DESCR: 'Commercial bank, savings bank, or savings assoc.',
            },
            71: {
                DESCR: 'Credit union, mortgage company, or finance company',
            },
            72: {DESCR: 'Life insurance company', },
            8: {DESCR: 'Affiliate institution', },
            9: {DESCR: 'Other type of purchaser', },
        },
    },
    ACTION: {
        DISP_NAME: 'Action Taken',
        CHOICES: {
            1: {DESCR: 'Loan originated', },
            2: {DESCR: 'Application approved but not accepted', },
            3: {DESCR: 'Application denied', },
            4: {DESCR: 'Application withdrawn by applicant', },
            5: {DESCR: 'File closed for incompleteness', },
            6: {DESCR: 'Purchased loan', },
            7: {DESCR: 'Preapproval request denied', },
            8: {DESCR: 'Preapproval request approved but not accepted', },
        },
    },
    RACE: {
        DISP_NAME: 'Race',
        CHOICES: {
            'American Indian or Alaska Native': {
                DESCR: 'American Indian or Alaska Native'
            },
            'Asian': {
                DESCR: 'Asian'
            },
            'Black or African American': {
                DESCR: 'Black or African American'
            },
            'Native Hawaiian or Other Pacific Islander': {
                DESCR: 'Native Hawaiian or Other Pacific Islander'
            },
            'White': {
                DESCR: 'White'
            },
            '2 or more minority races': {
                DESCR: '2 or more minority races'
            },
            'Joint': {
                DESCR: 'Joint'
            },
            'Free Form Text Only': {
                DESCR: 'Free Form Text Only'
            },
            'Race Not Available': {
                DESCR: 'Race Not Available'
            },
        },
    },
    PURPOSE: {
        DISP_NAME: 'Purpose',
        CHOICES: {
            1: {DESCR: 'Home purchase', },
            2: {DESCR: 'Home improvement', },
            31: {DESCR: 'Refinancing', },
            32: {DESCR: 'Cash-out refinancing', },
            4: {DESCR: 'Other purpose', },
            5: {DESCR: 'Not applicable', },
        },
    },
    PROD_TYPE: {
        DISP_NAME: 'Product Type',
        CHOICES: {
            'Conventional:First Lien': {DESCR: 'Conventional:First Lien'},
            'FHA:First Lien': {DESCR: 'FHA:First Lien'},
            'VA:First Lien': {DESCR: 'VA:First Lien'},
            'FSA/RHS:First Lien': {DESCR: 'FSA/RHS:First Lien'},
            'Conventional:Subordinate Lien': {
                DESCR: 'Conventional:Subordinate Lien'
            },
            'FHA:Subordinate Lien': {DESCR: 'FHA:Subordinate Lien'},
            'VA:Subordinate Lien': {DESCR: 'VA:Subordinate Lien'},
            'FSA/RHS:Subordinate Lien': {DESCR: 'FSA/RHS:Subordinate Lien'},
        },
    },
    LTV: {
        DISP_NAME: LTV_DISP_NAME,
        CHOICES: {
            0: {
                DESCR: LTV_0_DESCR,
                LOW_VAL: 0,
                HI_VAL: 49.99,
            },
            50: {
                DESCR: '50% to 70%',
                LOW_VAL: 50,
                HI_VAL: 69.99,
            },
            70: {
                DESCR: '70% to 90%',
                LOW_VAL: 70,
                HI_VAL: 89.99,
            },
            90: {
                DESCR: '90% to 100%',
                LOW_VAL: 90,
                HI_VAL: 99.99,
            },
            100: {
                DESCR: 'Over 100%',
                LOW_VAL: 100,
                HI_VAL: MAX_DB_INT,
            },
        },
    },
    LOAN_AMT: {
        DISP_NAME: 'Loan Amount',
        CHOICES: {
            0: {
                DESCR: 'Under $100,000',
                LOW_VAL: 0,
                HI_VAL: 99999.99,
            },
            100000: {
                DESCR: '$100,000 - $200,000',
                LOW_VAL: 100000,
                HI_VAL: 199999.99,
            },
            200000: {
                DESCR: '$200,000 - $300,000',
                LOW_VAL: 200000,
                HI_VAL: 299999.99,
            },
            300000: {
                DESCR: '$300,000 - $400,000',
                LOW_VAL: 300000,
                HI_VAL: 399999.99,
            },
            400000: {
                DESCR: '$400,000 - $500,000',
                LOW_VAL: 400000,
                HI_VAL: 499999.99,
            },
            500000: {
                DESCR: 'Over $500,000',
                LOW_VAL: 500000,
                HI_VAL: MAX_DB_INT,
            },
        },
    },
    YEAR: {
        DISP_NAME: 'Year',
        CHOICES: {
            2018: {DESCR: '2018', },
            2019: {DESCR: '2019', },
            2020: {DESCR: '2020', },
            2021: {DESCR: '2021', },
            # 2022: {DESCR: '2022',  # not available yet!
        },
    },
    INT_RATE: {
        DISP_NAME: 'Int. Rate',
        CHOICES: {
            0: {
                DESCR: '0% - 1%',
                LOW_VAL: 0.000,
                HI_VAL: .999,
            },
            1: {
                DESCR: '1% - 2%',
                LOW_VAL: 1.000,
                HI_VAL: 1.999,
            },
            2: {
                DESCR: '2% - 3%',
                LOW_VAL: 2.000,
                HI_VAL: 2.999,
            },
            3: {
                DESCR: '3% - 4%',
                LOW_VAL: 3.000,
                HI_VAL: 3.999,
            },
            4: {
                DESCR: '4% - 5%',
                LOW_VAL: 4.000,
                HI_VAL: 4.999,
            },
            5: {
                DESCR: '5% - 6%',
                LOW_VAL: 5.000,
                HI_VAL: 5.999,
            },
            6: {
                DESCR: 'Greater than 6%',
                LOW_VAL: 6.000,
                HI_VAL: MAX_DB_INT,
            },
        },
    },
}


def get_flds():
    return FIELDS


def get_disp_name(fld_nm):
    ret = ''
    fld = FIELDS.get(fld_nm, None)
    if fld:
        ret = fld[DISP_NAME]
    return ret


def get_full_choices_dict(fld_nm: str) -> dict:
    if fld_nm in FIELDS:
        return FIELDS[fld_nm][CHOICES]
    else:
        return None


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    choices = {}
    if fld_nm in FIELDS:
        choices = deepcopy(get_full_choices_dict(fld_nm))
        for key in choices:
            choices[key] = choices[key][DESCR]
    return choices


def get_choice(fld_nm, choice):
    return FIELDS[fld_nm][CHOICES][choice]


def get_choice_descr(fld_nm, choice):
    choice_dict = get_choice(fld_nm, choice)
    return choice_dict[DESCR]


def get_col_hrd_nm(fld_nm, choice):
    return f'{get_disp_name(fld_nm)}: {get_choice_descr(fld_nm, choice)}'


def is_valid_choice(fld_nm, choice) -> bool:
    return choice in get_choices(fld_nm)


def is_range_fld(fld_nm):
    """
    If ANY value is a range, all must be.
    """
    choices = get_full_choices_dict(fld_nm)
    for choice in choices:
        # we could just as well check for HI_VAL!
        if LOW_VAL in choices[choice]:
            return True
    return False


def get_low_val(fld_nm, choice):
    if is_range_fld(fld_nm):
        choice = int(choice)
        return get_choice(fld_nm, choice)[LOW_VAL]
    else:
        return None


def get_high_val(fld_nm, choice):
    if is_range_fld(fld_nm):
        choice = int(choice)
        return get_choice(fld_nm, choice)[HI_VAL]
    else:
        return None
