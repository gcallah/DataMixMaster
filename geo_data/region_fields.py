from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

from geo_data.consts import (
    POP2020,
    POP2020_DESCR,
    POP2020_DISP_NAME,
)
REGION_NM = 'name'
REGION_CODE = 'code'

TEST_FLD_NM = REGION_CODE
TEST_FLD_DISP_NM = 'Region Code'

DIV_LINK = 'division_link'
DIVISIONS = 'Divisions'

REGION_FIELDS = {
    REGION_CODE: {
        DISP_NAME: TEST_FLD_DISP_NM,
        DESCR: 'The code for the region',
        cflds.IS_KEY_FLD: 1,
    },
    REGION_NM: {
        DISP_NAME: 'Region Name',
        DESCR: 'The name of the region',
    },
    POP2020: {
        DISP_NAME: POP2020_DISP_NAME,
        DESCR: POP2020_DESCR,
    },
    DIV_LINK: {
        DISP_NAME: DIVISIONS,
        DESCR: 'A link to the divisions for this region.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return REGION_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(REGION_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(REGION_FIELDS, fld_nm)
