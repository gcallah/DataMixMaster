from common.form_filler import (
    DESCR, DISP_NAME
)
import common.fields as cflds

from geo_data.consts import (
    FIPS,
    FIPS_DISP_NM,
)

STATE_NM = 'name'
STATE_CODE = 'code'
STATE_CODE_DISP_NM = 'State Code'
DIVISION = 'division'

TEST_FLD_NM = STATE_CODE
TEST_FLD_DISP_NM = STATE_CODE_DISP_NM

STATE_FIELDS = {
    STATE_CODE: {
        DISP_NAME: STATE_CODE_DISP_NM,
        DESCR: 'The code for the region',
        cflds.IS_KEY_FLD: 1,
    },
    STATE_NM: {
        DISP_NAME: 'State Name',
        DESCR: 'The name of the region',
    },
    FIPS: {
        DISP_NAME: FIPS_DISP_NM,
        DESCR: 'FIPS for this state',
    },
    DIVISION: {
        DISP_NAME: 'Division',
        DESCR: 'The US division for this state.',
    },
    cflds.MORE_INFO: {
        DISP_NAME: cflds.MORE_INFO_DISP_NM,
        DESCR: 'A link to more on this state.',
        cflds.MARKDOWN: 1,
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
