from common.form_filler import (
    DESCR,
    DISP_NAME
)

import common.fields as cflds
from common.fields import (
    IS_KEY_FLD,
    MARKDOWN,
    MORE_INFO,
    MORE_INFO_DISP_NM,
)

from common.api_consts import (
    CNTRY_CODE,
    CNTRY_CODE2,
    CNTRY_NM,
)

from geo_data.consts import (
    POP2020,
    POP2020_DESCR,
    POP2020_DISP_NAME,
)

TEST_FLD_NM = POP2020
TEST_FLD_DISP_NM = POP2020_DISP_NAME

COUNTRY_FIELDS = {
    CNTRY_CODE: {
        DISP_NAME: 'Code',
        DESCR: 'The 3-character code for the country',
        IS_KEY_FLD: 1,
    },
    CNTRY_NM: {
        DISP_NAME: 'Name',
        DESCR: 'The name of the country',
    },
    CNTRY_CODE2: {
        DISP_NAME: '2-Code',
        DESCR: 'The 2-character code for the country',
    },
    POP2020: {
        DISP_NAME: POP2020_DISP_NAME,
        DESCR: POP2020_DESCR,
    },
    MORE_INFO: {
        DISP_NAME: MORE_INFO_DISP_NM,
        DESCR: 'A link to more information.',
        MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return COUNTRY_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(COUNTRY_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(COUNTRY_FIELDS, fld_nm)
