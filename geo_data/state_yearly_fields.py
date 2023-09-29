"""
In contrast to many of the fields files, this one is mostly just constants for
the field names. As of now, we don't ever query this data to get a table back,
so we don't need the usual field structure.
And we don't need tests for the functions below, since right now we don't use
them. I leave them in only because the cost of doing so is very low, and we
might need them one day.
"""
import common.fields as cflds

from common.fields import (
    IS_KEY_FLD,
)

from common.form_filler import (
    DESCR, DISP_NAME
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

"""
We may not need the fields data structure for this data, but I leave
the template here just in case.
"""
STATE_ANN_FIELDS = {
    STATE_CODE: {
        DISP_NAME: 'State code',
        DESCR: 'The code for the state',
        IS_KEY_FLD: 1,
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
