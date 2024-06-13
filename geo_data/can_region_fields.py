from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

from geo_data.can_prov_fields import (  # noqa F401
    POP2022,
    POP2022_DISP_NAME,
)
REGION_NM = 'name'
REGION_CODE = 'code'

TEST_FLD_NM = REGION_CODE
TEST_FLD_DISP_NM = 'Region Code'

PROV_LINK = 'province_link'
PROVINCES = 'Provinces'

REGION_FIELDS = {
    REGION_CODE: {
        DISP_NAME: TEST_FLD_DISP_NM,
        cflds.IS_KEY_FLD: 1,
    },
    REGION_NM: {
        DISP_NAME: 'Region Name',
    },
    POP2022: {
        DISP_NAME: POP2022_DISP_NAME,
    },
    PROV_LINK: {
        DISP_NAME: PROVINCES,
        DESCR: 'A link to the provinces for this region.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return REGION_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(REGION_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(REGION_FIELDS, fld_nm)
