from backendcore.data.form_filler import (
    CHOICES,
    DISP_NAME,
    DESCR,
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

CRR = 'crr'
CBR = 'cbr'
POOL_AGE = 'pool_age'
POOL_COUNT = 'pool_count'
SPECIAL_ELIGIBILITY_PRGRM_HOME_READY = 'special_eligibilty_program_home_ready'
SPECIAL_ELIGIBILITY_PRGRM_HFA = 'special_eligibilty_program_hfa'
SPECIAL_ELIGIBILITY_PRGRM_REFINE_NOW = 'special_eligibity_program_refine_now'
SPECIAL_ELIGIBILITY_PRGRM_OTHER = 'special_eligibilty_program_other'
SPECIAL_ELIGIBILITY_PRGRM_NOT_APPLICABLE = ('special_eligibility_program'
                                            '_not_applicable')
SOCIAL_DENSITY_SCORE_SDS = 'social_density_score'
SOCIAL_CRITERIA_SHARE = 'social_critera_share'
IR_BUYDOWN = 'ir_buydown'
IR_BUYDOWN_MODERATE = 'ir_buydown_moderate'
IR_BUYDOWN_SIGNIFICANT = "ir_buydown_significant"
IR_BUYDOWN_OTHER = "ir_buydown_other"
LOW_MODERATE_INCOME_PCT = 'low_moderate_income_pct'

FIELDS = {
    AGENCY: {
        DISP_NAME: "Agency",
        CHOICES: {
            'FHLMC': {DESCR: 'FHLMC', },
            'FNMA': {DESCR: 'FNMA', },
            'GNMA1': {DESCR: 'GNMA1', },
            'GNMA2': {DESCR: 'GNMA2', },
        },
    },
    **shflds.SHARED_FLDS,
    CBR: {
        DISP_NAME: 'CBR',
        FLD_TYPE: FLOAT,
    },
    CRR: {
        DISP_NAME: 'CRR',
        FLD_TYPE: FLOAT,
    },
    POOL_AGE: {
        DISP_NAME: 'Pool Age',
    },
    POOL_COUNT: {
        DISP_NAME: 'Pool Count',
        DESCR: 'Count of pool',
        FLD_TYPE: FLOAT,
    },
    SPECIAL_ELIGIBILITY_PRGRM_HOME_READY: {
        DISP_NAME: 'Special Eligibility Program Home Ready',
        DESCR: 'Percentage of loans eligible for home ready program',
        FLD_TYPE: FLOAT,
    },
    SPECIAL_ELIGIBILITY_PRGRM_HFA: {
        DISP_NAME: 'Special Eligibility Program HFA',
        DESCR: 'Percentage of loans eligible for HFA program',
        FLD_TYPE: FLOAT,
    },
    SPECIAL_ELIGIBILITY_PRGRM_REFINE_NOW: {
        DISP_NAME: 'Special Eligibility Program Refine Now',
        DESCR: 'Percentage of loans eligible for refine now program',
        FLD_TYPE: FLOAT,
    },
    SPECIAL_ELIGIBILITY_PRGRM_OTHER: {
        DISP_NAME: 'Special Eligibility Program Other',
        DESCR: 'Percentage of loans eligible for other special programs',
        FLD_TYPE: FLOAT,
    },
    SPECIAL_ELIGIBILITY_PRGRM_NOT_APPLICABLE: {
        DISP_NAME: 'Special ELIGIBILITY Program Not Applicable',
        DESCR: 'Percentage of loans not eligible for any special program',
        FLD_TYPE: FLOAT,
    },
    SOCIAL_DENSITY_SCORE_SDS: {
        DISP_NAME: 'Social Density Score (SDS)',
        FLD_TYPE: FLOAT,
    },
    SOCIAL_CRITERIA_SHARE: {
        DISP_NAME: "Social Criteria Share",
        FLD_TYPE: FLOAT,
    },
    IR_BUYDOWN: {
        DISP_NAME: "IR Buydown %",
        DESCR: 'Interest rate buydown percentage',
        FLD_TYPE: FLOAT,
    },
    IR_BUYDOWN_MODERATE: {
        DISP_NAME: "IR Buydown Moderate %",
        DESCR: 'Interest rate buydown percentage for moderate cases',
        FLD_TYPE: FLOAT,
    },
    IR_BUYDOWN_SIGNIFICANT: {
        DISP_NAME: 'IR Buydown Significant %',
        DESCR: 'Interest rate buydown percentage for significant cases',
        FLD_TYPE: FLOAT,
    },
    IR_BUYDOWN_OTHER: {
        DISP_NAME: "IR Buydown Other %",
        DESCR: 'Interest rate buydown percentage for other cases',
        FLD_TYPE: FLOAT,
    },
    LOW_MODERATE_INCOME_PCT: {
        DISP_NAME: "Low Moderate Impact",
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
