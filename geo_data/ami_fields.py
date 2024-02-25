from backendcore.data.form_filler import (
    CHOICES,
    DESCR,
    DISP_NAME,
)
import backendcore.data.fields as cflds

from backendcore.data.db_connect import DB_ID

from geo_data.county_query import COUNTY_NM

YEAR = 'year'
YEAR_DISP_NM = 'Year'
FIPS = 'fips'
STATE = 'state'
AMI = 'median_income'

SAMPLE_YEAR = 2022

AMI_FIELDS = {
    DB_ID: {
        cflds.HIDDEN: 1,
        cflds.IS_KEY_FLD: 1,
    },
    YEAR: {
        DISP_NAME: YEAR_DISP_NM,
        DESCR: 'The calendar year the data submission covers',
        CHOICES: {
            2014: {DESCR: '2014', },
            2015: {DESCR: '2015', },
            2016: {DESCR: '2016', },
            2017: {DESCR: '2017', },
            2018: {DESCR: '2018', },
            2019: {DESCR: '2019', },
            2020: {DESCR: '2020', },
            2021: {DESCR: '2021', },
            2022: {DESCR: '2022', },
        },
    },
    FIPS: {
        DISP_NAME: 'FIPS',
        DESCR: 'FIPS code for the county',
    },
    COUNTY_NM: {
        DISP_NAME: 'County',
        DESCR: 'The name of the county',
    },
    STATE: {
        DISP_NAME: 'State',
        DESCR: 'The state the county is in',
    },
    AMI: {
        DISP_NAME: 'Area Median Income',
        DESCR: 'Area median income is the midpoint of an area’s income '
               + 'distribution. It is calculated annually by the Dept. '
               + 'of Housing and Urban Development. ',
    },
    cflds.MORE_INFO: {
        DISP_NAME: 'County Info',
        DESCR: 'A link to more on this county.',
        cflds.MARKDOWN: 1,
    },
}


def get_flds() -> dict:
    return AMI_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(AMI_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(AMI_FIELDS, fld_nm)


def get_full_choices_dict(fld_nm: str) -> dict:
    return cflds.get_full_choices_dict(AMI_FIELDS, fld_nm)


def get_choices(fld_nm: str) -> dict:
    """
    For dropdowns for choices.
    """
    return cflds.get_choices(AMI_FIELDS, fld_nm)


def get_choice(fld_nm: str, choice) -> dict:
    return cflds.get_choice(AMI_FIELDS, fld_nm, choice)
