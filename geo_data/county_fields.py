from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds
from backendcore.data.fields import (
    FLD_TYPE,
    FLOAT,
    HOVER,
    INT,
    IS_KEY_FLD,
    LINK,
    LINK_ACTIVATE,
    MARKDOWN,
    MORE_INFO,
    MORE_INFO_DISP_NM,
    VAL,
)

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
CTRACT_LINK = 'census_tract_link'
TEST_FLD_NM = FIPS
TEST_FLD_DISP_NM = FIPS_DISP_NM
FIPS_LEN = 5

COUNTY_FIELDS = {
    FIPS: {
        DISP_NAME: 'FIPS',
        DESCR: 'FIPS code for the county.',
        IS_KEY_FLD: 1,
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
        LINK: f'/{GEO_DATA}/{USSTATE}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    POP2020: {
        DISP_NAME: 'Population (2020 census)',
        DESCR: 'County population according to the 2020 census.',
        FLD_TYPE: INT,
    },
    AREA: {
        DISP_NAME: 'Area (sq. miles)',
        DESCR: 'County area in square miles',
        FLD_TYPE: FLOAT,
    },
    CSA: {
        DISP_NAME: 'Core Statistical Area',
        DESCR: 'The core statistical area of the county.',
    },
    CTRACT_LINK: {
        DISP_NAME: 'Census Tracts',
        DESCR: 'A link to the census tracts in this county.',
        MARKDOWN: 1,
    },
    MORE_INFO: {
        DISP_NAME: MORE_INFO_DISP_NM,
        DESCR: 'A link to more on this county.',
        MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return COUNTY_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(COUNTY_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(COUNTY_FIELDS, fld_nm)
