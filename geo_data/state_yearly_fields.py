"""
In contrast to many of the fields files, this one is mostly just constants for
the field names. As of now, we don't ever query this data to get a table back,
so we don't need the usual field structure.
And we don't need tests for the functions below, since right now we don't use
them. I leave them in only because the cost of doing so is very low, and we
might need them one day.
"""
from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)

import backendcore.data.fields as cflds

from backendcore.data.fields import (
    IS_KEY_FLD,
    YEAR,
)

from geo_data.state_fields import (
    STATE_CODE,
)

# field names:
AUTO_DEBT = 'auto_debt'
CREDIT_CARD_DEBT = 'credit_card_debt'
MORTGAGE_DEBT = 'mortgage_debt'
STUDENT_LOAN_DEBT = 'student_loan_debt'
AUTO_DELINQ = 'auto_delinq'
CREDIT_CARD_DELINQ = 'credit_card_delinq'
MORTGAGE_DELINQ = 'mortgage_delinq'
STUDENT_LOAN_DELINQ = 'student_loan_delinq'
AUTO_SECUR = 'auto_secur'
CREDIT_CARD_SECUR = 'credit_card_secur'
STUDENT_LOAN_SECUR = 'student_loan_secur'
FHL_BALANCE = 'FHL_balance'
FNM_BALANCE = 'FNM_balance'
GNM_BALANCE = 'GNM_balance'
FHL_RES_BALANCE = 'FHL_res_balance'
FNM_RES_BALANCE = 'FNM_res_balance'
GNM_RES_BALANCE = 'GNM_res_balance'
FHL_MULTI_BALANCE = 'FHL_multi_balance'
FNM_MULTI_BALANCE = 'FNM_multi_balance'
GNM_MULTI_BALANCE = 'GNM_multi_balance'


MILL_OF_US_DOLLARS = 'Millions of US dollars'
DOLS_PER_HHOLD = 'US dollars per household'
PCT_OF_HHOLDS = 'Percentage of households'

STATE_ANN_FIELDS = {
    STATE_CODE: {
        DISP_NAME: 'State code',
        DESCR: 'The code for the state',
        IS_KEY_FLD: 1,
    },
    YEAR: {
        DISP_NAME: 'Year',
        DESCR: 'The year of the data.',
    },
    AUTO_DEBT: {
        DISP_NAME: 'Auto Debt',
        DESCR: DOLS_PER_HHOLD,
    },
    CREDIT_CARD_DEBT: {
        DISP_NAME: 'Credit Card Debt',
        DESCR: DOLS_PER_HHOLD,
    },
    MORTGAGE_DEBT: {
        DISP_NAME: 'Mortgage Debt',
        DESCR: DOLS_PER_HHOLD,
    },
    STUDENT_LOAN_DEBT: {
        DISP_NAME: 'Student Loan Debt',
        DESCR: DOLS_PER_HHOLD,
    },
    AUTO_DELINQ: {
        DISP_NAME: 'Auto Debt Delinquency',
        DESCR: PCT_OF_HHOLDS,
    },
    CREDIT_CARD_DELINQ: {
        DISP_NAME: 'Credit Card Delinquency',
        DESCR: PCT_OF_HHOLDS,
    },
    MORTGAGE_DELINQ: {
        DISP_NAME: 'Mortgage Delinquency',
        DESCR: PCT_OF_HHOLDS,
    },
    STUDENT_LOAN_DELINQ: {
        DISP_NAME: 'Student Loan Delinquency',
        DESCR: PCT_OF_HHOLDS,
    },
    AUTO_SECUR: {
        DISP_NAME: 'Auto Debt Securitized',
        DESCR: DOLS_PER_HHOLD,
    },
    CREDIT_CARD_SECUR: {
        DISP_NAME: 'Credit Card Debt Securitized',
        DESCR: DOLS_PER_HHOLD,
    },
    STUDENT_LOAN_SECUR: {
        DISP_NAME: 'Student Loan Debt Securitized',
        DESCR: DOLS_PER_HHOLD,
    },
    FHL_BALANCE: {
        DISP_NAME: 'Outstanding FHL Balance',
        DESCR: MILL_OF_US_DOLLARS,
    },
    FNM_BALANCE: {
        DISP_NAME: 'Outstanding FNM Balance',
        DESCR: MILL_OF_US_DOLLARS,
    },
    GNM_BALANCE: {
        DISP_NAME: 'Outstanding GNM Balance',
        DESCR: MILL_OF_US_DOLLARS,
    },
    FHL_RES_BALANCE: {
        DISP_NAME: 'Freddie Mac',
        DESCR: MILL_OF_US_DOLLARS,
    },
    FNM_RES_BALANCE: {
        DISP_NAME: 'Fannie Mae',
        DESCR: MILL_OF_US_DOLLARS,
    },
    GNM_RES_BALANCE: {
        DISP_NAME: 'Ginnie Mae',
        DESCR: MILL_OF_US_DOLLARS,
    },
    FHL_MULTI_BALANCE: {
        DISP_NAME: 'Freddie Mac',
        DESCR: MILL_OF_US_DOLLARS,
    },
    FNM_MULTI_BALANCE: {
        DISP_NAME: 'Fannie Mae',
        DESCR: MILL_OF_US_DOLLARS,
    },
    GNM_MULTI_BALANCE: {
        DISP_NAME: 'Ginnie Mae',
        DESCR: MILL_OF_US_DOLLARS,
    },
}


def get_flds() -> dict:
    return STATE_ANN_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(STATE_ANN_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(STATE_ANN_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
