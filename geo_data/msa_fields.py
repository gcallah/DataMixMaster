from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

from geo_data.consts import (
    FIPS,
)

FIPS_DISP_NM = 'FIPS'
MSA_NM = 'name'
STATES = 'states'
TEST_FLD_NM = FIPS
TEST_FLD_DISP_NM = FIPS_DISP_NM
FIPS_LEN = 5

MSA_FIELDS = {
    FIPS: {
        DISP_NAME: 'FIPS',
        DESCR: 'Federal Information Processing Standards code',
    },
    MSA_NM: {
        DISP_NAME: 'MSA',
        DESCR: 'Metropolitan Statistical Area',
    },
    STATES: {
        DESCR: 'The state(s) the MSA is in',
        cflds.HIDDEN: 1,
    },
}


def get_flds() -> dict:
    return MSA_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(MSA_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(MSA_FIELDS, fld_nm)
