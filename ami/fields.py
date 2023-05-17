from common.form_filler import (
    CHOICES, DESCR, DISP_NAME
)
import common.fields as cflds

YEAR = 'year'
YEAR_DISP_NM = 'Year'
FIPS = 'fips'
STATE = 'state'
COUNTY = 'county'
AMI = 'ami'
VERY_LOW = 'very_low'
LOW = 'low'
HP_ELIG = 'hp_elig'
PREV_YEAR_AMI = 'prev_year_ami'
CHANGE_FROM_PREV_YEAR = 'change_from_prev_year'
TOTAL_TRACTS = 'total_tracts'

SAMPLE_YEAR = 2022

AMI_FIELDS = {
    YEAR: {
        DISP_NAME: YEAR_DISP_NM,
        DESCR: 'The calendar year the data submission covers',
        CHOICES: {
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
    STATE: {
        DISP_NAME: 'State',
        DESCR: 'The state the county is in',
    },
    COUNTY: {
        DISP_NAME: 'County',
        DESCR: 'The county name',
    },
    AMI: {
        DISP_NAME: 'Area Median Income',
        DESCR: 'Area median income is the midpoint of an area’s income '
               + 'distribution. It is calculated annually by the Dept. '
               + 'of Housing and Urban Development. ',
    },
    VERY_LOW: {
        DISP_NAME: 'Very Low Income',
        DESCR: 'Very Low Income (at or below 50% of AMI)',
    },
    LOW: {
        DISP_NAME: 'Low Income',
        DESCR: 'Low Income (at or below 80% of AMI)',
    },
    HP_ELIG: {
        DISP_NAME: 'Low Income',
        DESCR: '',
    },
    PREV_YEAR_AMI: {
        DISP_NAME: "Previous Year's AMI",
        DESCR: '',
    },
    CHANGE_FROM_PREV_YEAR: {
        DISP_NAME: 'Change from Previous Year',
        DESCR: '',
    },
    TOTAL_TRACTS: {
        DISP_NAME: 'Total Tracts',
        DESCR: '',
    },
}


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
