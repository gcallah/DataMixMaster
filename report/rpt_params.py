"""
What a client needs to send to get a report.
"""
import common.form_filler as ff
import datasource.data_fmts as dfmt
import datasource.stype as styp
import api_server.run_query as rq

# These should be eliminated once we cutover to form_filler style.
TYPE = 'type'
FORM = 'form'
BOOL = 'bool'
STR = 'str'
VAL = 'val'
NAME = 'name'
LIST = 'list'
URL = 'url'
METHOD = 'method'


REPORT_PARAMS = {
    TYPE: FORM,
    FORM: [
        {
            NAME: 'api_ids',
            TYPE: STR,
            LIST: True,
            VAL: [],
        },
        {
            NAME: 'fmt',
            TYPE: STR,
            VAL: 'json'
        },
        {
            NAME: 'page',
            TYPE: BOOL,
            VAL: False
        },
        {
            NAME: 'freq',
            TYPE: STR,
            VAL: None
        },
        {
            NAME: 'origin',
            TYPE: STR,
            VAL: None
        },
        {
            NAME: rq.SORT,
            TYPE: STR,
            VAL: None
        },
        {
            NAME: rq.FILTER,
            TYPE: STR,
            VAL: rq.STRIP_NAN
        }
    ],
    URL: "/fetch_data",
    METHOD: "GET"
}

# cutting over to the newer form_filler style:
API_IDS = 'api_ids'
FORMAT = 'fmt'
PAGE = 'page'
FREQ = 'freq'
ORIGIN = 'origin'
SORT = rq.SORT
FILTER = rq.FILTER

RPT_PARAMS = [
    {
        ff.FLD_NM: 'api_ids',
        LIST: True,
    },
    {
        ff.FLD_NM: 'fmt',
        ff.DEFAULT: dfmt.JSON,
        ff.CHOICES: dfmt.get_valid_fmts(),
    },
    {
        ff.FLD_NM: 'page',
        TYPE: BOOL,
        ff.DEFAULT: False
    },
    {
        ff.FLD_NM: 'freq',
        ff.QSTN: 'What is its time period?',
        ff.CHOICES: styp.get_stype_map()
    },
    {
        ff.FLD_NM: 'origin',
    },
    {
        ff.FLD_NM: rq.SORT,
        ff.DEFAULT: None
    },
    {
        ff.FLD_NM: rq.FILTER,
        ff.DEFAULT: rq.STRIP_NAN
    }
]


def get_rpt_params():
    return RPT_PARAMS
