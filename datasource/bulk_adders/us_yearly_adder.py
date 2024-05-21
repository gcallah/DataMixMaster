from copy import deepcopy

import api_data.api_query as apis
import common.api_consts as capi
from common.api_consts import (
    ACTIVE,
    API_ID,
    API_NM,
    API_SUBSET,
    CAT_CODE,
    CITE,
    COL_HDR_PATH,
    COUNTRY,
    CREATE_DATE,
    CREATOR,
    DATA_COL,
    DATA_PATH,
    DESCR,
    DOMAIN,
    DTYPE,
    KEY_TYPE,
    LEGACY,
    PK_NM,
    SOURCE,
    START_DATE,
    STYPE,
    UNITS,
    URL,
)

from data.domain import (
    CUMULATIVE,
    PERCENT,
)

from datasource.sources.dmm_source import (
    DMM_CREATOR,
    DMM_DATA_PATH,
    DMM_HDR_PATH,
    DMM_LEGACY,
    NY_FED,
)
import backendcore.data.db_connect as dbc
import geo_data.state_query as stq
from geo_data.state_fields import (STATE_CODE, STATE_NM)

NAME = 'name'
CODE = 'code'

DEBT_COLS_DICT = {
    "auto_debt":
    {
        NAME: "Auto Debt",
        CODE: 'YRLY_AUTO_DBT',
    },
    "auto_secur":
    {
        NAME: "Auto Debt Securitized",
        CODE: 'YRLY_AUTO_SECUR',
    },
    "credit_card_debt":
    {
        NAME: "Credit Card Debt",
        CODE: 'YRLY_CC_DBT',
    },
    "credit_card_secur":
    {
        NAME: "Credit Card Debt Securitized",
        CODE: 'YRLY_CC_SECUR',
    },
    "student_loan_debt":
    {
        NAME: "Student Loan Debt",
        CODE: 'YRLY_STDNT_DBT',
    },
    "student_loan_secur":
    {
        NAME: "Student Loan Debt Securitized",
        CODE: 'YRLY_STDNT_SECUR',
    },
}

DELIQ_COLS_DICT = {
    "auto_delinq":
    {
        NAME: 'Auto Debt Delinquencies',
        CODE: 'YRLY_AUTO_DELIQ',
    },
    "credit_card_delinq":
    {
        NAME: "Credit Card Debt Delinquencies",
        CODE: "YRLY_CC_DELIQ",
    },
    "student_loan_delinq":
    {
        NAME: "Student Loan Debt Delinquencies",
        CODE: "YRLY_STDNT_DELIQ",
    },
}

YRLY_TEMPLATE = {
    CREATOR: DMM_CREATOR,
    DESCR: '',
    CITE: NY_FED,
    SOURCE: NY_FED,
    CAT_CODE: 'MACRO',
    STYPE: '1Y',
    START_DATE: '2003',
    COUNTRY: 'USA',
    ACTIVE: True,
    API_SUBSET: {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1},
    COL_HDR_PATH: DMM_HDR_PATH,
    LEGACY: DMM_LEGACY,
    DATA_PATH: DMM_DATA_PATH,
    PK_NM: 'year',
    KEY_TYPE: 'BY_NAME',
    DTYPE: 'time series',
    'format': 'json',
    'loader': 'UrlLoader',
    CREATE_DATE: '2024-03-22'
  }

BASE_URL = ('https://api.datamixmaster.com/GeoData/USStateYearly/Reports/')
DEBT_URL = BASE_URL + 'yrly_debt/'
DELINQ_URL = BASE_URL + 'yrly_deliq/'


def add_datasource():
    states = stq.fetch_dict()
    for state in states:
        full_state = states[state]
        st_nm = full_state.get(STATE_NM)
        st_cd = full_state.get(STATE_CODE)
        for fld in DEBT_COLS_DICT:
            api_nm = st_nm + ": " + DEBT_COLS_DICT.get(fld).get(NAME)
            print(DEBT_COLS_DICT.get(fld).get(CODE))
            print(st_cd)
            api_id = "US_" + DEBT_COLS_DICT.get(fld).get(CODE) + "_" + st_cd
            source = deepcopy(YRLY_TEMPLATE)
            source[API_ID] = api_id
            source[capi.STATE_CODE] = st_cd
            source[API_NM] = api_nm
            source[DATA_COL] = fld
            source[URL] = DEBT_URL + st_cd
            source[DOMAIN] = CUMULATIVE
            source[UNITS] = '$ per household'
            dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                           doc=source, with_date=False)
        for fld in DELIQ_COLS_DICT:
            api_nm = st_nm + ": " + DELIQ_COLS_DICT.get(fld).get(NAME)
            api_id = "US_" + DELIQ_COLS_DICT.get(fld).get(CODE) + "_" + st_cd
            source = deepcopy(YRLY_TEMPLATE)
            source[API_ID] = api_id
            source[capi.STATE_CODE] = st_cd
            source[API_NM] = api_nm
            source[DATA_COL] = fld
            source[URL] = DELINQ_URL + st_cd
            source[DOMAIN] = PERCENT
            source[UNITS] = '% of households'
            dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                           doc=source, with_date=False)


def main():
    add_datasource()


if __name__ == '__main__':
    main()
