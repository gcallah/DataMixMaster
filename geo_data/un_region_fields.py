from common.form_filler import (
    DESCR,
    DISP_NAME
)
import common.fields as cflds

UN_REGION = 'UN Region'
UN_REGION_NM = 'name'
UN_REGION_CODE = 'name'

UN_REG_FIELDS = {
    UN_REGION_NM: {
        DISP_NAME: 'Region Name',
        DESCR: 'The name for the region',
        cflds.IS_KEY_FLD: 1,
    },
}


def get_flds() -> dict:
    return UN_REG_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(UN_REG_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(UN_REG_FIELDS, fld_nm)
