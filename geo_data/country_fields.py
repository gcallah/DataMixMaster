from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)

import backendcore.data.fields as cflds
from backendcore.data.fields import (
    DEC_PLACES,
    DSRC_LINK,
    FLD_TYPE,
    FLOAT,
    INT,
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

AREA = 'land_area'
DENSITY = 'pop_density'
FERT_RATE = 'fertility_rate'
MED_AGE = 'median_age'
MIGRANTS = 'net_migrants'

COUNTRY_DATA = 'Country Data'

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
        FLD_TYPE: INT,
    },
    AREA: {
        DISP_NAME: 'Land Area',
        DESCR: 'The area of the country in square kilometers',
        FLD_TYPE: INT,
    },
    DENSITY: {
        DISP_NAME: 'Pop. Density',
        DESCR: 'People per square kilometer',
        FLD_TYPE: INT,
    },
    FERT_RATE: {
        DISP_NAME: 'Fertility Rate',
        DESCR: 'The average number of children per female over a lifetime',
        FLD_TYPE: FLOAT,
        DEC_PLACES: 2,
    },
    MED_AGE: {
        DISP_NAME: 'Median Age',
        DESCR: 'Median age for the country',
        FLD_TYPE: INT,
    },
    DSRC_LINK: {
        DISP_NAME: COUNTRY_DATA,
        DESCR: 'Data sets we provide on this country.',
        MARKDOWN: 1,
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
