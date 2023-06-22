from common.form_filler import (
    DESCR, DISP_NAME
)
import common.fields as cflds

REGION_NM = 'region_name'
REGION_CODE = 'region_code'

REGION_FIELDS = {
    REGION_CODE: {
        DISP_NAME: 'Region Code',
        DESCR: 'The code for the region',
        cflds.IS_KEY_FLD: 1,
    },
    REGION_NM: {
        DISP_NAME: 'Region Name',
        DESCR: 'The name of the region',
    },
}


def get_flds() -> dict:
    return REGION_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(REGION_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(REGION_FIELDS, fld_nm)
