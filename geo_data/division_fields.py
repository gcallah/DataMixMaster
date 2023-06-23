from common.form_filler import (
    DESCR,
    DISP_NAME
)
import common.fields as cflds

DIV_NM = 'name'
DIV_CODE = 'code'
REGION_CODE = 'reg_code'

DIV_CODE_DISP = 'Division Code'
TEST_FLD_NM = DIV_CODE
TEST_FLD_DISP_NM = DIV_CODE_DISP
DIV_FIELDS = {
    DIV_CODE: {
        DISP_NAME: DIV_CODE_DISP,
        DESCR: 'The code for the division',
        cflds.IS_KEY_FLD: 1,
    },
    DIV_NM: {
        DISP_NAME: 'Division Name',
        DESCR: 'The name of the division',
    },
    REGION_CODE: {
        DISP_NAME: 'Region',
        DESCR: 'The region the division is in',
    }
}


def get_flds() -> dict:
    return DIV_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(DIV_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(DIV_FIELDS, fld_nm)
