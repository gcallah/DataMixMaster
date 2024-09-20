from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME,
)

from backendcore.data.fields import (
    DATE_LEN,
    FLD_TYPE,
    FLOAT,
    HIDDEN,
    INT,
    WIDTH,
)
from backendcore.common.constants import OBJ_ID_NM

ACLS = 'acls'
ACTIVE_LOAN_COUNT = 'active_loan_count'
AGENCY = "agency"
AOLS = 'aols'
BZDAYS = 'business_days'
COUPON = "coupon"
CPR = 'conditional_prepayment_rate'
CURRENT_COUPON = 'current_coupon'
DATE = 'factor_date'
DAY_COUNT_ADJ_CPR = 'day_count_adj_cpr'
DAY_COUNT_ADJ_SMM = 'day_count_adj_smm'
DTI = ' debt_to_income'
FICO = 'fico'
FORBEARANCE = 'forbearance'
GROSS_COUPON = 'gross_coupon'
LOAN_AGE = 'loan_age'
LTV = 'loan_to_value'
NOT_APPLICABLE = 'not_applicable'
NOT_AVAILABLE = 'not_available'
NO_WORKOUT = 'no_workout'
NUMBER_OF_LOANS = 'number_of_loans'
ORIGINAL_UPB = 'original_upb'
OTHER_WORKOUT = 'other_workout'
PREVIOUS_BALANCE = 'previous_balance'
REFIINCENTIVE = 'refinance_incentive'
REM_TERM = 'remaining_term'
REPAYMENT = 'repayment'
SATO = 'sato'
SCHEDULED_BALANCE = 'scheduled_balance'
SMM = 'smm'
TEST_FLD_DISP_NM = 'Object Id'
TEST_FLD_NM = OBJ_ID_NM
TRIAL_PERIOD = 'trial_period'
UPB = "unpaid_balance"
VINTAGE = 'vintage'
WAOLS = 'waols'

IN_MIL = '(Mil. of $)'
IN_MILLIONS = 'in millions of US dollars'

SHARED_FLDS = {
    OBJ_ID_NM: {
        DISP_NAME: TEST_FLD_DISP_NM,
        HIDDEN: True,
    },
    COUPON: {
        DISP_NAME: 'Coupon Bucket',
    },
    DATE: {
        DISP_NAME: 'Date',
        WIDTH: DATE_LEN,
    },
    ORIGINAL_UPB: {
        DISP_NAME: 'Original Balance ' + IN_MIL,
        DESCR: 'Original balance ' + IN_MILLIONS,
        FLD_TYPE: FLOAT,
    },
    UPB: {
        DISP_NAME: 'Unpaid Balance ' + IN_MIL,
        DESCR: 'Unpaid principal balance ' + IN_MILLIONS,
        FLD_TYPE: FLOAT,
    },
    NUMBER_OF_LOANS: {
        DISP_NAME: 'Number of Loans',
        DESCR: 'Num of loans in pool',
        FLD_TYPE: INT,
    },
    CURRENT_COUPON: {
        DISP_NAME: 'Current Coupon',
        DESCR: 'PMMS rate at factor date',
        FLD_TYPE: FLOAT,
    },
    CPR: {
        DISP_NAME: 'Conditional Prepayment Rate',
        DESCR: 'Pool 1mo CPR',
        FLD_TYPE: FLOAT,
    },
    GROSS_COUPON: {
        DISP_NAME: 'Gross Coupon',
        FLD_TYPE: FLOAT,
    },
    REM_TERM: {
        DISP_NAME: 'Remaining Term',
        FLD_TYPE: INT,
    },
    LOAN_AGE: {
        DISP_NAME: 'Loan Age',
        FLD_TYPE: INT,
    },
    VINTAGE: {
        DISP_NAME: 'Loan Vintage',
        FLD_TYPE: INT,
    },
    AOLS: {
        DISP_NAME: 'AOLS($)',
        DESCR: 'Aggregate original loan size',
        FLD_TYPE: FLOAT,
    },
    ACLS: {
        DISP_NAME: 'ACLS($)',
        DESCR: 'Aggregate current loan size',
        FLD_TYPE: FLOAT,
    },
    WAOLS: {
        DISP_NAME: 'WAOLS($)',
        DESCR: 'Weighted average original loan size',
        FLD_TYPE: FLOAT,
    },
    FICO: {
        DISP_NAME: 'FICO score',
        DESCR: 'Original FICO',
        FLD_TYPE: INT,
    },
    LTV: {
        DISP_NAME: 'LTV',
        DESCR: 'Original loan-to-value',
        FLD_TYPE: FLOAT,
    },
    DTI: {
        DISP_NAME: ' DTI',
        DESCR: 'Orig debt-to-income ratio',
        FLD_TYPE: FLOAT,
    },
    SATO: {
        DISP_NAME: 'SATO',
        DESCR: 'WAC-PMMS, at origination',
        FLD_TYPE: FLOAT,
    },
    REFIINCENTIVE: {
        DISP_NAME: 'REFIINCENTIVE',
        DESCR: 'WAC-PMMS at factor date',
        FLD_TYPE: FLOAT,
    },
    BZDAYS: {
        DISP_NAME: 'BzDays',
        DESCR: 'Business days in collection period',
        FLD_TYPE: INT,
    },
    PREVIOUS_BALANCE: {
        DISP_NAME: 'Previous Balance ' + IN_MIL,
        DESCR: 'Prior-month current balance ' + IN_MILLIONS,
        FLD_TYPE: FLOAT,
    },
    SCHEDULED_BALANCE: {
        DISP_NAME: 'Scheduled Balance ' + IN_MIL,
        DESCR: 'Prior-month balance minus scheduled principal ' + IN_MILLIONS,
        FLD_TYPE: FLOAT,
    },
    SMM: {
        DISP_NAME: 'SMM',
        DESCR: 'Single monthly mortality',
        FLD_TYPE: FLOAT,
    },
    ACTIVE_LOAN_COUNT: {
        DISP_NAME: 'Active Loan Count',
        DESCR: 'Number of active loans',
        FLD_TYPE: INT,
    },
    DAY_COUNT_ADJ_SMM: {
        DISP_NAME: 'DayCountAdjSMM',
        DESCR: 'Day count adjusted single monthly mortality',
        FLD_TYPE: FLOAT,
    },
    DAY_COUNT_ADJ_CPR: {
        DISP_NAME: 'DayCountAdjCPR',
        DESCR: 'Day count adjusted conditional prepayment rate',
        FLD_TYPE: FLOAT,
    },
    FORBEARANCE: {
        DISP_NAME: 'Forbearance (%)',
        DESCR: 'Percentage of loans under forbearance',
        FLD_TYPE: FLOAT,
    },
    REPAYMENT: {
        DISP_NAME: 'Repayment (%)',
        DESCR: 'Percentage of loans under repayment plan',
        FLD_TYPE: FLOAT,
    },
    TRIAL_PERIOD: {
        DISP_NAME: 'Trial Period (%)',
        DESCR: 'Percentage of loans under trial repayment plan',
        FLD_TYPE: FLOAT,
    },
    OTHER_WORKOUT: {
        DISP_NAME: 'Other Workout (%)',
        DESCR: 'Percentage of loans under other workout plans',
        FLD_TYPE: FLOAT,
    },
    NO_WORKOUT: {
        DISP_NAME: 'No Workout (%)',
        DESCR: 'Percentage of loans with no workout',
        FLD_TYPE: FLOAT,
    },
    NOT_APPLICABLE: {
        DISP_NAME: ' Not Applicable (%)',
        DESCR: 'Percentage of loans where workout is not applicable',
        FLD_TYPE: FLOAT,
    },
    NOT_AVAILABLE: {
        DISP_NAME: 'Not Available (%)',
        DESCR: 'Percentage of loans where workout status is not available',
        FLD_TYPE: FLOAT,
    },
}
