"""
What a client needs to send to get a report.
"""
import common.form_filler as ff

import datasource.data_fmts as dfmt
import datasource.freq as frq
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

REPORT_PARAMS = {
    TYPE: FORM,
    FORM: [
        {
            NAME: API_IDS,
            TYPE: STR,
            LIST: True,
            VAL: [],
        },
        {
            NAME: FMT,
            TYPE: STR,
            VAL: dfmt.JSON,
        },
        {
            NAME: PAGE,
            TYPE: BOOL,
            VAL: False
        },
        {
            NAME: FREQ,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: ORIGIN,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: SORT,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: MISSING_DATA,
            TYPE: STR,
            VAL: md.REMOVE
        },
        {
            NAME: START_DATE,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: END_DATE,
            TYPE: STR,
            VAL: None
        },
    ],
    URL: "/fetch_data",
    METHOD: "GET"
}


# cutting over to the newer form_filler style:

RPT_PARAMS = [
    {
        ff.FLD_NM: TITLE,
        ff.QSTN: "Choose a title for your report",
        ff.RECOMMENDED_PAGE: 1,
    },
    {
        ff.FLD_NM: API_IDS,
        ff.QSTN: "Select the data sources for your report",
        ff.TYPECAST: ff.LIST,
        ff.RECOMMENDED_PAGE: 1,
    },
    {
        ff.FLD_NM: FORMAT,
        ff.QSTN: "What is the data format for your report",
        ff.DEFAULT: dfmt.JSON,
        ff.CHOICES: dfmt.get_valid_fmts(),
        ff.RECOMMENDED_PAGE: NO_PAGE,
    },
    {
        ff.FLD_NM: PAGE,
        ff.QSTN: "Do you want the report paged",
        ff.TYPECAST: ff.BOOL,
        ff.DEFAULT: False,
        ff.RECOMMENDED_PAGE: NO_PAGE,
    },
    {
        ff.FLD_NM: FREQ,
        ff.QSTN: "Choose the report's calendar frequency",
        ff.CHOICES: frq.get_freq_map(),
        ff.RECOMMENDED_PAGE: 2,
        URL_NAME: STYPES,
    },
    {
        ff.FLD_NM: SORT,
        ff.QSTN: "How do you want the report sorted",
        ff.DEFAULT: sord.get_def_order(),
        ff.CHOICES: sord.get_order_map(),
        ff.RECOMMENDED_PAGE: 2,
    },
    {
        ff.FLD_NM: MISSING_DATA,
        ff.QSTN: "What should we do with rows with missing data",
        ff.DEFAULT: md.REMOVE,
        ff.CHOICES: md.get_missing_data_map(),
        ff.RECOMMENDED_PAGE: 2,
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
        }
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
        }
    },
]


def get_rpt_params():
    return RPT_PARAMS
