from backendcore.data.form_filler import (
    DESCR,
    DISP_NAME
)
import backendcore.data.fields as cflds

from geo_data.consts import (  # noqa F401
    CAPITAL,
)
CAN_PROV_NM = 'name'
CAN_PROV_CODE = 'code'
CAN_PROV_TYPE = 'type'
MORE_INFO = cflds.MORE_INFO
PROV_NM = 'Province Name'
REGION = 'region_code'
WIKIDATA_ID = 'wikidataId'
POP2022 = 'pop2022'
POP2022_DISP_NAME = 'Pop. (2022)'
GDP = 'GDP'

TEST_FLD_NM = CAN_PROV_NM
TEST_FLD_DISP_NM = PROV_NM

CAN_PROV_FIELDS = {
    CAN_PROV_CODE: {
        DISP_NAME: 'Province Code',
        cflds.IS_KEY_FLD: 1,
    },
    CAN_PROV_NM: {
        DISP_NAME: PROV_NM,
    },
    CAPITAL: {
        DISP_NAME: 'Capital',
    },
    REGION: {
        DISP_NAME: 'Region',
    },
    CAN_PROV_TYPE: {
        DISP_NAME: 'Type',
    },
    POP2022: {
        DISP_NAME: POP2022_DISP_NAME,
    },
    GDP: {
        DISP_NAME: GDP,
        DESCR: 'Millions of Canadian Dollars',
    },
    MORE_INFO: {
        DISP_NAME: cflds.MORE_INFO_DISP_NM,
        cflds.MARKDOWN: 1,
    },
    cflds.DSRC_LINK: {
        DISP_NAME: 'Provincial Data',
        DESCR: 'Data sets we provide on this province.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return CAN_PROV_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(CAN_PROV_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(CAN_PROV_FIELDS, fld_nm)
