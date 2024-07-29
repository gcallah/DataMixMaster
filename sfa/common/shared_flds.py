from backendcore.data.form_filler import (
    CHOICES,
    DESCR,
    DISP_NAME,
)
from backendcore.data.fields import (
    FLD_TYPE,
    FLOAT,
    HIDDEN,
    INT,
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


SHARED_FLDS = {
    OBJ_ID_NM: {
        DISP_NAME: TEST_FLD_DISP_NM,
        HIDDEN: True,
    },
    AGENCY: {
        DISP_NAME: "Agency Bucket",
        CHOICES: {
            '_FHLOAN': {DESCR:'FH Loan', },
            '_FNLOAN': {DESCR:'FN Loan', },
        }
    },
    DATE: {
        DISP_NAME: 'Date Bucket',
    },
    ORIGINAL_UPB: {
        DISP_NAME: 'Original Unpaid Balance',
        DESCR: 'Original Unpaid Balance in dollars',
        FLD_TYPE: FLOAT,
    },
    UPB: {
        DISP_NAME: 'Unpaid Balance',
        DESCR: 'Unpaid Balance in dollars',
        FLD_TYPE: FLOAT,
    },
    COUPON: {
        DISP_NAME: 'Coupon Bucket',
    },
    NUMBER_OF_LOANS: {
        DISP_NAME: 'Number of Loans',
        DESCR: 'Number of Loans in dollars',
        FLD_TYPE: INT,
    },
    CURRENT_COUPON: {
        DISP_NAME: 'Current Coupon',
        DESCR: 'Current Coupon in dollars',
        FLD_TYPE: FLOAT,
    },
    CPR: {
        DISP_NAME: 'Conditional Prepayment Rate',
        DESCR: ' Conditional Prepayment Rate in dollars',
        FLD_TYPE: FLOAT,
    },
    GROSS_COUPON: {
        DISP_NAME: 'Gross Coupon',
        DESCR: 'Gross Coupon in dollars',
        FLD_TYPE: FLOAT,
    },
    REM_TERM: {
        DISP_NAME: 'Rem Term',
        DESCR: 'Real Earnings Management Term',
        FLD_TYPE: INT,
    },
    LOAN_AGE: {
        DISP_NAME: 'Loan Age',
        DESCR: ' Loan Age',
        FLD_TYPE: INT,
    },
    VINTAGE: {
        DISP_NAME: 'Vintage',
        DESCR: 'Vintage',
        FLD_TYPE: INT,
    },
    AOLS: {
        DISP_NAME: 'AOLS($)',
        DESCR: 'Agreement of Loss',
        FLD_TYPE: FLOAT,
    },
    ACLS: {
        DISP_NAME: 'ACLS($)',
        DESCR: 'Allowance for Credit Losses',
        FLD_TYPE: FLOAT,
    },
    WAOLS: {
        DISP_NAME: 'WAOLS($)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    FICO: {
        DISP_NAME: 'FICO',
        DESCR: 'FICO score',
        FLD_TYPE: INT,
    },
    LTV: {
        DISP_NAME: 'LTV',
        DESCR: 'Loan-to-value',
        FLD_TYPE: FLOAT,
    },
    DTI: {
        DISP_NAME: ' DTI',
        DESCR: ' Debt-to-Income',
        FLD_TYPE: FLOAT,
    },
    SATO: {
        DISP_NAME: 'SATO',
        DESCR: 'Spread at Organisation',
        FLD_TYPE: FLOAT,
    },
    REFIINCENTIVE: {
        DISP_NAME: 'REFIINCENTIVE',
        DESCR: 'Refinance Incentive',
        FLD_TYPE: FLOAT,
    },
    BZDAYS: {
        DISP_NAME: 'BzDays',
        DESCR: 'business_days',
        FLD_TYPE: INT,
    },
    PREVIOUS_BALANCE: {
        DISP_NAME: 'Previous Balance',
        DESCR: 'Previous Balance in dollars',
        FLD_TYPE: FLOAT,
    },
    SCHEDULED_BALANCE: {
        DISP_NAME: 'Scheduled Balance',
        DESCR: 'Scheduled Balance in dollars',
        FLD_TYPE: FLOAT,
    },
    SMM: {
        DISP_NAME: 'SMM',
        DESCR: 'Single Monthly Mortality',
        FLD_TYPE: FLOAT,
    },
    ACTIVE_LOAN_COUNT: {
        DISP_NAME: 'Active Loan Count',
        DESCR: 'Actice loand count in dollars',
        FLD_TYPE: INT,
    },
    DAY_COUNT_ADJ_SMM: {
        DISP_NAME: 'DayCountAdjSMM',
        DESCR: 'Daycount Adjustment Single Monthly Mortality',
        FLD_TYPE: FLOAT,
    },
    DAY_COUNT_ADJ_CPR: {
        DISP_NAME: 'DayCountAdjCPR',
        DESCR: 'Day Count Adjustment Conditional Payment Rate',
        FLD_TYPE: FLOAT,
    },
    FORBEARANCE: {
        DISP_NAME: 'Forbearance (%)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    REPAYMENT: {
        DISP_NAME: 'Repayment (%)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    TRIAL_PERIOD: {
        DISP_NAME: 'Trial Period (%)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    OTHER_WORKOUT: {
        DISP_NAME: 'Other Workout (%)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    NO_WORKOUT: {
        DISP_NAME: 'No Workout (%)',
        FLD_TYPE: FLOAT,
    },
    NOT_APPLICABLE: {
        DISP_NAME: ' Not Applicable (%)',
        DESCR: '',
        FLD_TYPE: FLOAT,
    },
    NOT_AVAILABLE: {
        DISP_NAME: 'Not Available (%)',
        FLD_TYPE: FLOAT,
    },
}
