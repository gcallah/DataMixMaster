from common.form_filler import (
    DESCR, DISP_NAME
)
import common.fields as cflds

STATE_NM = 'name'
STATE_CODE = 'code'
STATE_CODE_DISP_NM = 'State Code'

TEST_FLD_NM = STATE_CODE
TEST_FLD_DISP_NM = STATE_CODE_DISP_NM

STATE_FIELDS = {
    STATE_CODE: {
        DISP_NAME: STATE_CODE_DISP_NM,
        DESCR: 'The code for the region',
        cflds.IS_KEY_FLD: 1,
    },
    STATE_NM: {
        DISP_NAME: 'State Name',
        DESCR: 'The name of the region',
    },
}


def get_flds() -> dict:
    return STATE_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(STATE_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(STATE_FIELDS, fld_nm)
