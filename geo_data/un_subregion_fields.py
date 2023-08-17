from common.form_filler import (
    DESCR, DISP_NAME, MARKDOWN,
)
import common.fields as cflds

from geo_data.un_region_fields import UN_REGION
import geo_data.country_consts as cntr

UN_SUB_REG_NM = 'name'
UN_SUB_REG_CODE = 'code'
UN_SUBREGION = "UNSubRegion"

SUBREG_CODE_DISP = 'Sub-region Code'

TEST_FLD_NM = UN_SUB_REG_CODE
TEST_FLD_DISP_NM = SUBREG_CODE_DISP

UN_SUB_REG_FIELDS = {
    UN_SUB_REG_CODE: {
        DISP_NAME: SUBREG_CODE_DISP,
        DESCR: 'The code for the sub-region',
        cflds.IS_KEY_FLD: 1,
    },
    UN_SUB_REG_NM: {
        DISP_NAME: 'Sub-region Name',
        DESCR: 'The name of the sub-region',
    },
    UN_REGION: {
        DISP_NAME: 'Region name',
        DESCR: "The name of the sub-region's region",
    },
    cntr.CNTRY_COLLECT: {
        DISP_NAME: cntr.CNTRY_COLLECT,
        DESCR: 'A link to the countries in this subregion',
        MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return UN_SUB_REG_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(UN_SUB_REG_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(UN_SUB_REG_FIELDS, fld_nm)
