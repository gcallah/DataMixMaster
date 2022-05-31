"""
What a client needs to send to get a report.
"""
import api_server.run_query as rq

# These should be eliminated once we standardize on where these constants
# should live.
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
