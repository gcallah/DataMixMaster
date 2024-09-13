from backendcore.data.form_filler import (
    CHOICES,
    DESCR,
    DISP_NAME,
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    FLOAT,
)

import sfa.risk_span.common.shared_flds as shflds
from sfa.risk_span.common.shared_flds import ( # noqa F401
    TEST_FLD_NM,
    TEST_FLD_DISP_NM,
    OBJ_ID_NM,
    ORIGINAL_UPB,
    DATE,
    AGENCY,
    COUPON,
)

SERVICER = "servicer"
WACLS = 'wacls'
CURTAILMENT = 'curtailment'
CURRENT_LTV = 'current_ltv'
CURRENT = 'current'
DQ_30 = 'dq_30'
DQ_60 = 'dq_60'
DQ_60PLS = 'dq_60pls'
DQ_90 = 'dq_90'
DQ_90PLS = 'dq_90pls'
DQ_120 = 'dq_120'
DQ_150 = 'dq_150'
DQ_180PLS = 'dq_180pls'
HPA = 'hpa'

FIELDS = {
    AGENCY: {
        DISP_NAME: "Agency",
        CHOICES: {
            'FHLOAN': {DESCR: 'FH Loan', },
            'FNLOAN': {DESCR: 'FN Loan', },
        },
    },
    SERVICER: {
        DISP_NAME: 'Servicer',
        CHOICES: {
            'Chase': {DESCR: 'Chase', },
            'Complement': {DESCR: 'Complement', },
            'Lakeview': {DESCR: 'Lakeview', },
            'Matrix': {DESCR: 'Matrix', },
            'NewResidential': {DESCR: 'New Residential', },
            'PennyMac': {DESCR: 'PennyMac', },
            'Quicken': {DESCR: 'Quicken', },
            'TruistBank': {DESCR: 'Truist Bank', },
            'USBank': {DESCR: 'USBank', },
            'UWM': {DESCR: 'UWM', },
            'Wells': {DESCR: 'Wells Fargo', },
        },
    },
    **shflds.SHARED_FLDS,
    WACLS: {
        DISP_NAME: 'WACLS($)',
        DESCR: 'Weighted average current loan size',
        FLD_TYPE: FLOAT,
    },
    CURTAILMENT: {
        DISP_NAME: 'Curtailmennt (CPR)',
        DESCR: 'Curtailment based on conditional prepayment rate',
        FLD_TYPE: FLOAT,
    },
    CURRENT_LTV: {
        DISP_NAME: 'Current LTV (%)',
        DESCR: 'Current loan-to-value percentage',
        FLD_TYPE: FLOAT,
    },
    CURRENT: {
        DISP_NAME: 'Current',
        DESCR: 'Percentage of loans under forbearance',
        FLD_TYPE: FLOAT,
    },
    DQ_30: {
        DISP_NAME: 'DQ_30',
        DESCR: 'FN/FH $pool 30 days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_60: {
        DISP_NAME: 'DQ_60',
        DESCR: 'FN/FH $pool 60 days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_60PLS: {
        DISP_NAME: 'DQ_60pls',
        DESCR: 'FN/FH $pool 60+days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_90: {
        DISP_NAME: 'DQ_90',
        DESCR: 'FN/FH $pool 90 days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_90PLS: {
        DISP_NAME: 'DQ_90PLS',
        DESCR: 'FN/FH $pool 90+days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_120: {
        DISP_NAME: 'DQ_120',
        DESCR: 'FN/FH $pool 120 days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_150: {
        DISP_NAME: 'DQ_150',
        DESCR: 'FN/FH $pool 150 days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    DQ_180PLS: {
        DISP_NAME: 'DQ_180PLS',
        DESCR: 'FN/FH $pool 180+days DQ,GN %pool',
        FLD_TYPE: FLOAT,
    },
    HPA: {
        DISP_NAME: 'HPA',
        DESCR: 'Home Price Appreciation',
        FLD_TYPE: FLOAT,
    },
}


def get_flds() -> dict:
    return FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(FIELDS, fld_nm)


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    return cflds.get_choices(FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
