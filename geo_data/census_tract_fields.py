from backendcore.data.form_filler import (
    DESCR, DISP_NAME
)
import backendcore.data.fields as cflds

from backendcore.data.fields import (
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

from api_server.consts import (  # noqa F401
    GEO_DATA,
    RETRIEVE,
    STATE,
    USCNT,
)

YEAR = 'year'
STATE_FIPS = 'state_fips'
COUNTY_CODE = 'county_code'
CENSUS_TRACT = 'census_tract'
TOT_HOUSEHOLDS = 'total_households'
TOT_PEOPLE = 'total_people'
TOT_MALES = 'total_males'
TOT_FEMALES = 'total_females'
MSA_CODE = 'msa_code'
WHITES = 'whites'
BLACKS = 'blacks'
ASIANS = 'asians'
INDIANS = 'american_indians'
ISLANDS = 'pacific_islanders'
AVG_INCOME = 'avg_family_income'
WHITE_AVG_INCOME = 'avg_white_family_income'
BLACK_AVG_INCOME = 'avg_black_family_income'
HISP_AVG_INCOME = 'avg_hispanic_family_income'
INC_BELOW_POV = 'income_below_pov_level'
HHOLD_BELOW_POV = 'households_below_pov_lev'

CENSUS_TRACT_DISP_NM = 'Census Tract'

TEST_FLD_NM = CENSUS_TRACT
TEST_FLD_DISP_NM = CENSUS_TRACT_DISP_NM

CTRACT_FIELDS = {
    # we will add more fields as we go
    CENSUS_TRACT: {
        DISP_NAME: CENSUS_TRACT_DISP_NM,
        DESCR: 'The Census Bureau code for this tract',
        IS_KEY_FLD: 1,
    },
    COUNTY_CODE: {
        DISP_NAME: 'County',
        DESCR: 'The FIPS county code for the county that this tract is in',
        # semi-hardcoding the URL here is unfortunate;
        # we ought to find a way around this!
        LINK: f'/{GEO_DATA}/{USCNT}/{RETRIEVE}/{VAL}',
        LINK_ACTIVATE: HOVER,
    },
    MORE_INFO: {
        DISP_NAME: MORE_INFO_DISP_NM,
        DESCR: 'More information is not available for many census tracts.',
        MARKDOWN: 1,
    },
    AVG_INCOME: {
        DISP_NAME: 'Average family income',
        DESCR: 'The average income of families in this tract',
        FLD_TYPE: INT,
    },
    WHITE_AVG_INCOME: {
        DISP_NAME: 'Average white family income',
        DESCR: 'The average income of white families in this tract',
        FLD_TYPE: INT,
    },
    BLACK_AVG_INCOME: {
        DISP_NAME: 'Average black family income',
        DESCR: 'The average income of black families in this tract',
        FLD_TYPE: INT,
    },
    HISP_AVG_INCOME: {
        DISP_NAME: 'Average Hispanic family income',
        DESCR: 'The average income of Hispanic families in this tract',
        FLD_TYPE: INT,
    },
    TOT_PEOPLE: {
        DISP_NAME: 'Total people',
        DESCR: 'The Census Bureau count of people in this tract',
        FLD_TYPE: INT,
    },
    INC_BELOW_POV: {
        DISP_NAME: 'Income below poverty level',
        DESCR: 'Number of people for whom income is below poverty level',
        FLD_TYPE: INT,
    },
    HHOLD_BELOW_POV: {
        DISP_NAME: 'Households below poverty level',
        DESCR: 'Number of households for whom income is below poverty level',
        FLD_TYPE: INT,
    },
    TOT_MALES: {
        DISP_NAME: 'Males',
        DESCR: 'Number of males in this tract',
        FLD_TYPE: INT,
    },
    TOT_FEMALES: {
        DISP_NAME: 'Females',
        DESCR: 'Number of females in this tract',
        FLD_TYPE: INT,
    },
    WHITES: {
        DISP_NAME: 'Whites',
        DESCR: 'Number of whites in this tract',
        FLD_TYPE: INT,
    },
    BLACKS: {
        DISP_NAME: 'Blacks',
        DESCR: 'Number of blacks in this tract',
        FLD_TYPE: INT,
    },
    ASIANS: {
        DISP_NAME: 'Asians',
        DESCR: 'Number of Asians in this tract',
        FLD_TYPE: INT,
    },
    INDIANS: {
        DISP_NAME: 'American Indians',
        DESCR: 'Number of American Indians in this tract',
        FLD_TYPE: INT,
    },
    ISLANDS: {
        DISP_NAME: 'Pacific Islanders',
        DESCR: 'Number of Pacific Islanders in this tract',
        FLD_TYPE: INT,
    },
}


def get_flds() -> dict:
    return CTRACT_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(CTRACT_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(CTRACT_FIELDS, fld_nm)
