from common.form_filler import (
    DESCR,
    DISP_NAME
)
import common.fields as cflds

UN_REGION = 'UNRegion'
UN_REGION_NM = 'name'
UN_REGION_CODE = 'name'

UN_REG_DISP_NM = 'Region Name'
TEST_FLD_NM = UN_REGION_NM
TEST_FLD_DISP_NM = UN_REG_DISP_NM

UN_REG_FIELDS = {
    UN_REGION_NM: {
        DISP_NAME: UN_REG_DISP_NM,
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
