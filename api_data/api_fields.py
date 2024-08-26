import backendcore.data.form_filler as ff
import backendcore.data.fields as cflds

from common.api_consts import (  # noqa F401
    ACTIVE,
    CAT_CODE,
    CAT_CODE2,
    COUNTRY,
    DESCR,
    END_DATE,
    NAME,
    PROVINCE,
    START_DATE,
    STATE_CODE,
    STYPE,
)
from common.fields import (
    CHECKBOX,
    FLD_TYPE,
    HIDDEN,
    MAP,
)

import api_data.cat_query as caqry

import data.freq as frq

import geo_data.country_query as coqry
import geo_data.can_prov_query as cpqry
import geo_data.state_query as stqry

ADD = 'Add'
CAN_PROVINCE = 'Canadian Prov.'
CATEGORY = 'Category'
CATEGORY2 = 'Category 2'
DSRC_ID = 'dsrc_id'
DSRC_TYPE = 'dsrc_type'
ID = 'id'
ID_DISP = 'ID'
STATE = 'State'
FREQUENCY = 'Frequency'
SUBSET = 'subset'

DSRC_FIELDS = {
    ID: {
        ff.DISP_NAME: ID_DISP,
        HIDDEN: True,
    },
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
        MAP: caqry.get_choices(),
    },
    CAT_CODE2: {
        ff.DISP_NAME: CATEGORY2,
        ff.DESCR: 'The secondary category of the data source',
        MAP: caqry.get_choices(),
    },
    COUNTRY: {
        ff.DISP_NAME: 'Country',
        MAP: coqry.get_choices(),
    },
    STATE_CODE: {
        ff.DISP_NAME: STATE,
        MAP: stqry.get_choices(),
    },
    PROVINCE: {
        ff.DISP_NAME: CAN_PROVINCE,
        MAP: cpqry.get_choices(),
    },
    STYPE: {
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
        ff.DESCR: 'The ending date of the data (if not current)',
    },
    DESCR: {
        ff.DISP_NAME: 'Description',
        ff.DESCR: 'A description of the data when available',
        cflds.MAX_LEN: 80,
    },
}


def get_flds() -> dict:
    return DSRC_FIELDS


def get_fld_names() -> list:
    return cflds.get_fld_names(DSRC_FIELDS)


def get_disp_name(fld_nm: str) -> dict:
    return cflds.get_disp_name(DSRC_FIELDS, fld_nm)
