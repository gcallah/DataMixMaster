from common.form_filler import (
    DESCR,
    DISP_NAME
)
import common.fields as cflds
from common.fields import MORE_INFO

from api_server.consts import (
    GEO_DATA,
    RETRIEVE,
    USSTATE,
)

from geo_data.consts import (
    FIPS,
    POP2020,
)

FIPS_DISP_NM = 'FIPS'
COUNTY_NM = 'name'
STATE = 'state'
AREA = 'area_sqm'
CSA = 'csa'
TEST_FLD_NM = FIPS
TEST_FLD_DISP_NM = FIPS_DISP_NM
FIPS_LEN = 5

COUNTY_FIELDS = {
    FIPS: {
        DISP_NAME: 'FIPS',
        DESCR: 'FIPS code for the county.',
        cflds.IS_KEY_FLD: 1,
    },
    COUNTY_NM: {
        DISP_NAME: 'County',
        DESCR: 'The name of the county.',
    },
    STATE: {
        DISP_NAME: 'State',
        DESCR: 'The state the county is in.',
        # semi-hardcoding the URL here is unfortunate;
        # we ought to find a way around this!
        cflds.LINK: f'/{GEO_DATA}/{USSTATE}/{RETRIEVE}/{cflds.VAL}',
        cflds.LINK_ACTIVATE: cflds.HOVER,
    },
    POP2020: {
        DISP_NAME: 'Population (2020 census)',
        DESCR: 'County population according to the 2020 census.',
    },
    AREA: {
        DISP_NAME: 'Area (sq. miles)',
        DESCR: 'County area in square miles',
    },
    CSA: {
        DISP_NAME: 'Core Statistical Area',
        DESCR: 'The core statistical area of the county.',
    },
    MORE_INFO: {
        DISP_NAME: cflds.MORE_INFO_DISP_NM,
        DESCR: 'A link to more on this county.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return COUNTY_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(COUNTY_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(COUNTY_FIELDS, fld_nm)
