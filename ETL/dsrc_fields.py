import common.form_filler as ff
import common.fields as cflds
from common.api_consts import (  # noqa F401
    ACTIVE,
    CAT_CODE,
    CAT_CODE2,
    COUNTRY,
    DESCR,
    END_DATE,
    NAME,
    START_DATE,
    STATE_CODE,
)
from common.fields import (
    CHECKBOX,
    FLD_TYPE,
    MAP,
)
import data.freq as frq
import geo_data.country_query as cqry
import geo_data.state_query as sqry

ADD = 'Add'
CATEGORY = 'Category'
CATEGORY2 = 'Category 2'
DSRC_ID = 'dsrc_id'
DSRC_TYPE = 'dsrc_type'
STATE = 'State'
FREQ = 'freq'
FREQUENCY = 'Frequency'
SUBSET = 'subset'

DSRC_FIELDS = {
    ADD: {
        ff.DISP_NAME: ADD,
        ff.DESCR: 'Add this data source to report',
        FLD_TYPE: CHECKBOX,
    },
    NAME: {
        ff.DISP_NAME: 'Name',
        ff.DESCR: 'The name of the data source',
    },
    CAT_CODE: {
        ff.DISP_NAME: CATEGORY,
        ff.DESCR: 'The primary category of the data source',
    },
    CAT_CODE2: {
        ff.DISP_NAME: CATEGORY2,
        ff.DESCR: 'The secondary category of the data source',
    },
    COUNTRY: {
        ff.DISP_NAME: 'Country',
        ff.DESCR: 'The country of the data source',
        MAP: cqry.get_choices(),
    },
    STATE_CODE: {
        ff.DISP_NAME: STATE,
        ff.DESCR: 'The state of the data source',
        MAP: sqry.get_choices(),
    },
    FREQ: {
        ff.DISP_NAME: FREQUENCY,
        ff.DESCR: 'The frequency of the data',
        MAP: frq.get_choices(),
    },
    START_DATE: {
        ff.DISP_NAME: 'Start Date',
        ff.DESCR: 'The starting date of the data',
    },
    END_DATE: {
        ff.DISP_NAME: 'End Date',
        ff.DESCR: 'The ending date of the data (if not currernt)',
    },
    DESCR: {
        ff.DISP_NAME: 'Description',
        ff.DESCR: 'A description of the data when available',
    },
}


def get_flds() -> dict:
    return DSRC_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(DSRC_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(DSRC_FIELDS, fld_nm)
