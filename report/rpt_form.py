"""
What a client needs to send to get a report.
"""
from common.constants import FREQ

import common.form_filler as ff

import data.freq as frq

import datasource.missing_data as md

URL_NAME = 'url_name'


API_IDS = 'api_ids'
DATE_RANGE = 'DateRange'
FMT = 'fmt'
FORMAT = 'fmt'
MISSING_DATA = 'missing-data'
PAGE = 'page'
SPEC_FILE_NM = 'spec_file_nm'
STYPES = 'STypes'
TITLE = 'title'

NO_PAGE = -1


# cutting over to the newer form_filler style:

RPT_PARAMS = [
    {
        ff.FLD_NM: TITLE,
        ff.QSTN: "Choose a title for your report",
        ff.RECOMMENDED_PAGE: 1,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: API_IDS,
        ff.QSTN: "Select the data sources for your report",
        ff.TYPECAST: ff.LIST,
        ff.RECOMMENDED_PAGE: 1,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: FREQ,
        ff.QSTN: "Choose the report's calendar frequency",
        ff.CHOICES: frq.get_choices(),
        ff.RECOMMENDED_PAGE: 2,
        URL_NAME: STYPES,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: MISSING_DATA,
        ff.QSTN: "What should we do with rows with missing data",
        ff.DEFAULT: md.REMOVE,
        ff.CHOICES: md.get_choices(),
        ff.RECOMMENDED_PAGE: 2,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


def get_form_descr():
    return ff.get_form_descr(RPT_PARAMS)


def get_form():
    return RPT_PARAMS
