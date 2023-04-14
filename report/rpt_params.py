"""
What a client needs to send to get a report.
"""
import common.form_filler as ff

import data.freq as frq

import datasource.missing_data as md
import datasource.sort_order as sord

# Some of these should be eliminated once we cutover to form_filler style.
STR = 'str'
VAL = 'val'
TYPE = 'type'
FORM = 'form'
METHOD = 'method'
URL = 'url'
URL_NAME = 'url_name'

# These probably remain:
BOOL = 'bool'
NAME = 'name'
LIST = 'list'

SORT = 'sort'
MISSING_DATA = 'missing-data'

API_IDS = 'api_ids'
FMT = 'fmt'
FORMAT = 'fmt'
PAGE = 'page'
FREQ = 'freq'
ORIGIN = 'origin'
TITLE = 'title'
SPEC_FILE_NM = 'spec_file_nm'
START_DATE = 'start_date'
END_DATE = 'end_date'
STYPES = 'STypes'
DATE_RANGE = 'DateRange'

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
        ff.CHOICES: frq.get_freq_map(),
        ff.RECOMMENDED_PAGE: 2,
        URL_NAME: STYPES,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: SORT,
        ff.QSTN: "How do you want the report sorted",
        ff.DEFAULT: sord.get_def_order(),
        ff.CHOICES: sord.get_order_map(),
        ff.RECOMMENDED_PAGE: 2,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: MISSING_DATA,
        ff.QSTN: "What should we do with rows with missing data",
        ff.DEFAULT: md.REMOVE,
        ff.CHOICES: md.get_missing_data_map(),
        ff.RECOMMENDED_PAGE: 2,
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: START_DATE,
        ff.QSTN: "What is the report's start date",
        ff.OPT: True,
        ff.INPUT_TYPE: ff.DATE,
        ff.RECOMMENDED_PAGE: 2,
        URL_NAME: DATE_RANGE,
        ff.PARAMS: {
            ff.FLD_NM: API_IDS
        },
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
    {
        ff.FLD_NM: END_DATE,
        ff.QSTN: "What is the report's end date",
        ff.OPT: True,
        ff.INPUT_TYPE: ff.DATE,
        ff.RECOMMENDED_PAGE: 2,
        URL_NAME: DATE_RANGE,
        ff.PARAMS: {
            ff.FLD_NM: API_IDS
        },
        ff.PARAM_TYPE: ff.QUERY_STR,
    },
]


def get_form_descr():
    return ff.get_form_descr(RPT_PARAMS)


def get_rpt_params():
    return RPT_PARAMS
