from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

from geo_data.consts import (
    POP2020,
    POP2020_DESCR,
    POP2020_DISP_NAME,
)
from geo_data.region_consts import REGION

DIV_NM = 'name'
DIV_CODE = 'code'

STATE_LINK = 'state_link'
STATES = 'States'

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
    POP2020: {
        DISP_NAME: POP2020_DISP_NAME,
        DESCR: POP2020_DESCR,
    },
    REGION: {
        DISP_NAME: 'Region',
        DESCR: 'The region the division is in',
    },
    STATE_LINK: {
        DISP_NAME: STATES,
        DESCR: 'A link to the states for this division.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return DIV_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(DIV_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(DIV_FIELDS, fld_nm)
