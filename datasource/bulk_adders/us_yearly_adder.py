from copy import deepcopy

from common.api_consts import (
    COLS, DROP, RENAME, DOMAIN, CREATOR, DESCR, DATA_PATH, COL_HDR_PATH,
    ACTIVE, CAT_CODE, START_DATE, STYPE, COUNTRY, API_SUBSET, URL, PK_NM,
    CREATE_DATE, KEY_TYPE, DTYPE, STRUCT, DICT, ANY, ALL, DICT_TYPE, VAL,
    KEY, POS_TYPE, CITE, UNITS, LEGACY, PATHING_LEGACY, API_ID, API_NM,
)
from data.domain import (CUMULATIVE)

import geo_data.state_query as stq
from geo_data.state_fields import (STATE_NM, STATE_CODE)

from icecream import ic

NAME = 'name'
CODE = 'code'

COLS_DICT = {
    "auto_debt": {NAME: "Yearly Auto Debt",
                  CODE: 'YRLY_AUTO_DBT'},
    "auto_secur": {NAME: "Yearly Auto Secure",
                   CODE: 'YRLY_AUTO_SECUR'},
    "credit_card_debt": {NAME: "Yearly Credit Card Debt",
                         CODE: 'YRLY_CC_DBT'},
    "credit_card_secur": {NAME: "Yearly Credit Card Secure",
                          CODE: 'YRLY_CC_SECUR'},
    "student_loan_debt": {NAME: "Yearly Student Loan Debt",
                          CODE: 'YRLY_STDNT_DBT'},
    "student_loan_secur": {NAME: "Yearly Student Loan Secure",
                           CODE: 'YRLY_STDNT_SECUR'},
}

YRLY_TEMPLATE = {
    CREATOR: 'YEARLY_TEMP',
    DESCR: '',
    CITE: '',
    UNITS: '',
    CAT_CODE: 'MACRO',
    STYPE: '1Y',
    DOMAIN: CUMULATIVE,
    START_DATE: '2003',
    COUNTRY: 'USA',
    ACTIVE: True,
    API_SUBSET: {'KouKou': 1, 'SFA': 1, 'Africa': 0, 'Test': 1},
    COL_HDR_PATH: [
      {
        STRUCT: DICT,
        DICT_TYPE: VAL,
        POS_TYPE: ANY,
      },
      {STRUCT: DICT, DICT_TYPE: KEY, POS_TYPE: ALL}
    ],
    LEGACY: {PATHING_LEGACY: False},
    DATA_PATH: [
      {
        STRUCT: DICT,
        DICT_TYPE: VAL,
        POS_TYPE: ALL,
      },
      {STRUCT: DICT, DICT_TYPE: VAL, POS_TYPE: ALL}
    ],
    PK_NM: 'year',
    KEY_TYPE: 'BY_NAME',
    DTYPE: 'time series',
    'format': 'json',
    'loader': 'UrlLoader',
    CREATE_DATE: '2023/10/24'
  }

BASE_URL = ('https://api.datamixmaster.com/GeoData/USStateYearly/Reports'
            '/yrly_debt/')


def add_datasource():
    states = stq.fetch_dict()
    for state in states:
        full_state = states[state]
        st_nm = full_state.get(STATE_NM)
        st_cd = full_state.get(STATE_CODE)
        for fld in COLS_DICT:
            api_nm = st_nm + ": " + COLS_DICT.get(fld).get(NAME)
            api_id = "US_" + COLS_DICT.get(fld).get(CODE) + "_" + st_cd
            cols = {
                    "year": {RENAME: "Year"},
                    "state_code": {DROP: True},
                   }
            for s_fld in COLS_DICT:
                if (s_fld is not fld):
                    cols[s_fld] = {DROP: True}
                else:
                    cols[s_fld] = {RENAME: api_nm,
                                   DOMAIN: CUMULATIVE}

            source = deepcopy(YRLY_TEMPLATE)
            source[API_ID] = api_id
            source[STATE_CODE] = st_cd
            source[API_NM] = api_nm
            source[COLS] = cols
            source[URL] = BASE_URL + st_cd
            ic(source)


def main():
    add_datasource()


if __name__ == '__main__':
    main()
