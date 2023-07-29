from common.form_filler import (
    DESCR, DISP_NAME
)
import common.fields as cflds

from geo_data.un_subregion_fields import (UN_SUB_REG_NM)

UN_COUNTRY_NM = 'name'
UN_COUNTRY_CODE = 'three_char_code'
LAND_AREA = 'land_area'
MED_AGE = 'median_age'
NET_MIGRANTS = 'net_migrants'
POP_2020 = 'pop2020'
POP_DENS = 'pop_density'

UN_COUNTRY_DISP_NM = 'Country Name'
TEST_FLD_NM = UN_COUNTRY_NM
TEST_FLD_DISP_NM = UN_COUNTRY_DISP_NM

UN_COUNTRY_FIELDS = {
    UN_COUNTRY_CODE: {
        DISP_NAME: 'Country Code',
        DESCR: 'The code for the country',
        cflds.IS_KEY_FLD: 1,
    },
    UN_COUNTRY_NM: {
        DISP_NAME: UN_COUNTRY_DISP_NM,
        DESCR: 'The name of the country',
    },
    UN_SUB_REG_NM: {
        DISP_NAME: 'Subregion name',
        DESCR: "The name of the country's sub-region",
    },
    LAND_AREA: {
        DISP_NAME: 'Land Area',
        DESCR: "TBD",
    },
    MED_AGE: {
        DISP_NAME: 'Median Age',
        DESCR: "The country's median age in 2020",
    },
    NET_MIGRANTS: {
        DISP_NAME: "Net Migration",
        DESCR: "The number of net migrants in 2020",
    },
    POP_2020: {
        DISP_NAME: 'Population',
        DESCR: "The population of the country in 2020",
    },
    POP_DENS: {
        DISP_NAME: 'Population Density',
        DESCR: "The density of the population",
    },
}


def get_flds() -> dict:
    return UN_COUNTRY_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(UN_COUNTRY_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(UN_COUNTRY_FIELDS, fld_nm)
