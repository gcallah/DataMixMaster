from copy import deepcopy

import api_data.api_query as apis
import common.api_consts as capi
from common.api_consts import (
    COLS, DROP, RENAME, DOMAIN, CREATOR, DESCR, DATA_PATH, COL_HDR_PATH,
    ACTIVE, CAT_CODE, START_DATE, STYPE, COUNTRY, API_SUBSET, URL, PK_NM,
    CREATE_DATE, KEY_TYPE, DTYPE, CITE, UNITS, LEGACY, API_ID, API_NM,
    SOURCE,
)
from data.domain import (CUMULATIVE, PERCENT)
from datasource.sources.dmm_source import (
    DMM_CREATOR, NY_FED, DMM_LEGACY, DMM_HDR_PATH, DMM_DATA_PATH,
)
import backendcore.data.db_connect as dbc
import geo_data.state_query as stq
from geo_data.state_fields import (STATE_NM, STATE_CODE)

NAME = 'name'
CODE = 'code'

DEBT_COLS_DICT = {
    "auto_debt": {NAME: "Auto Debt",
                  CODE: 'YRLY_AUTO_DBT'},
    "auto_secur": {NAME: "Auto Debt Securitized",
                   CODE: 'YRLY_AUTO_SECUR'},
    "credit_card_debt": {NAME: "Credit Card Debt",
                         CODE: 'YRLY_CC_DBT'},
    "credit_card_secur": {NAME: "Credit Card Debt Securitized",
                          CODE: 'YRLY_CC_SECUR'},
    "student_loan_debt": {NAME: "Student Loan Debt",
                          CODE: 'YRLY_STDNT_DBT'},
    "student_loan_secur": {NAME: "Student Loan Debt Securitized",
                           CODE: 'YRLY_STDNT_SECUR'},
}

DELIQ_COLS_DICT = {
    "auto_delinq": {NAME: 'Auto Debt Deliquencies',
                    CODE: 'YRLY_AUTO_DELIQ'},
    "credit_card_delinq": {NAME: "Credit Card Debt Delinquencies",
                           CODE: "YRLY_CC_DELIQ"},
    "student_loan_delinq": {NAME: "Student Loan Debt Delinquencies",
                            CODE: "YRLY_STDNT_DELIQ"},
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
    CREATE_DATE: '2024/3/22'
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
            api_id = "US_" + DEBT_COLS_DICT.get(fld).get(CODE) + "_" + st_cd
            cols = {
                    "year": {RENAME: "Year"},
                    "state_code": {DROP: True},
                   }
            for s_fld in DEBT_COLS_DICT:
                if (s_fld is not fld):
                    cols[s_fld] = {DROP: True}
                else:
                    cols[s_fld] = {RENAME: api_nm}

            source = deepcopy(YRLY_TEMPLATE)
            source[API_ID] = api_id
            source[capi.STATE_CODE] = st_cd
            source[API_NM] = api_nm
            source[COLS] = cols
            source[URL] = DEBT_URL + st_cd
            source[DOMAIN] = CUMULATIVE
            source[UNITS] = '$ per household'
            ret = dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                                 doc=source, with_date=False)
        for fld in DELIQ_COLS_DICT:
            api_nm = st_nm + ": " + DELIQ_COLS_DICT.get(fld).get(NAME)
            api_id = "US_" + DELIQ_COLS_DICT.get(fld).get(CODE) + "_" + st_cd
            cols = {
                    "year": {RENAME: "Year"},
                    "state_code": {DROP: 'true'},
                   }
            for s_fld in DELIQ_COLS_DICT:
                if (s_fld is not fld):
                    cols[s_fld] = {DROP: True}
                else:
                    cols[s_fld] = {RENAME: api_nm}

            source = deepcopy(YRLY_TEMPLATE)
            source[API_ID] = api_id
            source[STATE_CODE] = st_cd
            source[API_NM] = api_nm
            source[COLS] = cols
            source[URL] = DELINQ_URL + st_cd
            source[DOMAIN] = PERCENT
            source[UNITS] = '% of households'
            dbc.insert_doc(db_nm=dbc.API_DB, collect_nm=apis.API_COLLECT,
                           doc=source, with_date=False)


def main():
    add_datasource()


if __name__ == '__main__':
    main()
