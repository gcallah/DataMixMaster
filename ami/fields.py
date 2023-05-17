from common.form_filler import CHOICES
from data.db_connect import MAX_DB_INT

YEAR = 'year'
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


FIELDS = {
    YEAR: {
        DISP_NAME: 'Year',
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
    },
    STATE: {
    },
    COUNTY: {
    },
    AMI: {
    },
    VERY_LOW: {
    },
    LOW: {
    },
    HP_ELIG: {
    },
    PREV_YEAR_AMI: {
    },
    CHANGE_FROM_PREV_YEAR: {
    },
    TOTAL_TRACTS: {
    },
}
