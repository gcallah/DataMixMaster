"""
What a client needs to send to get a report.
"""
import backendcore.data.form_filler as ff

from common.constants import FREQ
from common.api_consts import (  # noqa F401
    API_IDS,
    DATE_RANGE,
    STYPES,
)

import data.freq as frq

import datasource.missing_data as md

URL_NAME = 'url_name'


FMT = 'fmt'
FORMAT = 'fmt'
MISSING_DATA = 'missing-data'
PAGE = 'page'
SPEC_FILE_NM = 'spec_file_nm'
TITLE = 'title'

NO_PAGE = -1


# cutting over to the newer form_filler style:

RPT_PARAMS = [
    {
        ff.FLD_NM: API_IDS,
        ff.QSTN: "Select the data sources for your report",
        ff.TYPECAST: ff.LIST,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: TITLE,
        ff.QSTN: "Choose a title for your report",
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: FREQ,
        ff.QSTN: "Choose the report's calendar frequency",
        ff.CHOICES: frq.get_choices(),
        URL_NAME: STYPES,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: MISSING_DATA,
        ff.QSTN: "What should we do with rows with missing data",
        ff.DEFAULT: md.REMOVE,
        ff.CHOICES: md.get_choices(),
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


def get_form_descr():
    return ff.get_form_descr(RPT_PARAMS)


def get_form():
    return RPT_PARAMS
