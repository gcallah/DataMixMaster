from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)

import backendcore.data.fields as cflds

from backendcore.data.fields import (
    DSRC_LINK,
    FLD_TYPE,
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
    USDIVISION,
)

from geo_data.consts import (
    CAPITAL,
    CAPITAL_DISP_NAME,
    CAPITAL_DESCR,
    FIPS,
    FIPS_DISP_NM,
    MED_INC2020,
    MED_INC2020_DESCR,
    MED_INC2020_DISP_NAME,
    POP2020,
    POP2020_DISP_NAME,
    POP2020_DESCR,
)

COUNTY_LINK = 'county_link'
COUNTIES = 'Counties'
DIVISION = 'division'
STATE_NM = 'name'
STATE_CODE = 'code'
STATE_CODE_DISP_NM = 'State Code'
STATE_DATA = 'Our state data'

TEST_FLD_NM = STATE_CODE
TEST_FLD_DISP_NM = STATE_CODE_DISP_NM

STATE_FIELDS = {
    STATE_CODE: {
        DISP_NAME: STATE_CODE_DISP_NM,
        DESCR: 'The code for the region',
        IS_KEY_FLD: 1,
    },
    STATE_NM: {
        DISP_NAME: 'State Name',
        DESCR: 'The name of the region',
    },
    FIPS: {
        DISP_NAME: FIPS_DISP_NM,
        DESCR: 'FIPS for this state',
    },
    CAPITAL: {
        DISP_NAME: CAPITAL_DISP_NAME,
        DESCR: CAPITAL_DESCR,
    },
    POP2020: {
        DISP_NAME: POP2020_DISP_NAME,
        DESCR: POP2020_DESCR,
        FLD_TYPE: INT,
    },
    MED_INC2020: {
        DISP_NAME: MED_INC2020_DISP_NAME,
        DESCR: MED_INC2020_DESCR,
        FLD_TYPE: INT,
    },
    DIVISION: {
        DISP_NAME: 'Division',
        DESCR: 'The US division for this state.',
        # semi-hardcoding the URL here is unfortunate;
        # we ought to find a way around this!
        LINK: f'/{GEO_DATA}/{USDIVISION}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    DSRC_LINK: {
        DISP_NAME: STATE_DATA,
        DESCR: 'Data sets we provide on this state.',
        MARKDOWN: 1,
    },
    MORE_INFO: {
        DISP_NAME: MORE_INFO_DISP_NM,
        DESCR: 'A link to more on this state.',
        MARKDOWN: 1,
    },
    COUNTY_LINK: {
        DISP_NAME: COUNTIES,
        DESCR: 'A link to the counties for this state.',
        MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return STATE_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(STATE_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(STATE_FIELDS, fld_nm)


def main():
    print(f'{get_flds()=}')


if __name__ == '__main__':
    main()
