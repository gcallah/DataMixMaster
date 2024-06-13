"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
from copy import deepcopy

from functools import wraps

import backendcore.data.db_connect as dbc
from backendcore.data.fields import YEAR

from common.api_consts import (
    CITE,
    DATA,
    STATE_CODE,
    UNITS,
)
from common.constants import (
    CODE,
    NAME,
)


from data.caching import get_cache, DataCollection
from data.query import list_to_dict_multi_key

from geo_data.state_yearly_fields import (
    AUTO_DEBT,
    CREDIT_CARD_DEBT,
    MORTGAGE_DEBT,
    STUDENT_LOAN_DEBT,
    AUTO_DELINQ,
    CREDIT_CARD_DELINQ,
    MORTGAGE_DELINQ,
    STUDENT_LOAN_DELINQ,
    AUTO_SECUR,
    CREDIT_CARD_SECUR,
    STUDENT_LOAN_SECUR,
    FHL_BALANCE,
    FNM_BALANCE,
    GNM_BALANCE,
    FHL_RES_BALANCE,
    FNM_RES_BALANCE,
    GNM_RES_BALANCE,
    FHL_MULTI_BALANCE,
    FNM_MULTI_BALANCE,
    GNM_MULTI_BALANCE,
    MILL_OF_US_DOLLARS,
)

DEBT_TO_SECUR_MAP = {
    AUTO_DEBT: AUTO_SECUR,
    CREDIT_CARD_DEBT: CREDIT_CARD_SECUR,
    STUDENT_LOAN_DEBT: STUDENT_LOAN_SECUR,
}

STATE_YR_DB = dbc.GEO_DB
STATE_YR_COLLECT = 'USStatesYearly'

NY_FED = '[Federal Reserve Bank of New York](https://www.newyorkfed.org/)'
RECURSION = '[Recursion](https://www.recursionco.com/)'


# securitization %s:
SECUR_PCTS = {
    AUTO_DEBT: .12,
    CREDIT_CARD_DEBT: .06,
    STUDENT_LOAN_DEBT: .08,
}

TEST_STATE_CODE = 'IL'
TEST_YEAR = '2021'

TEST_STATE_YR = {
    STATE_CODE: TEST_STATE_CODE,
    YEAR: TEST_YEAR,
    AUTO_DEBT: 4630,
    CREDIT_CARD_DEBT: 3060,
    MORTGAGE_DEBT: 33570,
    STUDENT_LOAN_DEBT: 6110,
    AUTO_DELINQ: 3.87,
    CREDIT_CARD_DELINQ: 7.04,
    MORTGAGE_DELINQ: 0.62,
    STUDENT_LOAN_DELINQ: 4.71,
    FHL_BALANCE: 849877886,
    FNM_BALANCE: 1071463123,
    GNM_BALANCE: 1165651143,
    FHL_RES_BALANCE: 7777777,
    FNM_RES_BALANCE: 7777777,
    GNM_RES_BALANCE: 7777777,
    FHL_MULTI_BALANCE: 7777777,
    FNM_MULTI_BALANCE: 7777777,
    GNM_MULTI_BALANCE: 7777777,
}


def make_key(state_yr):
    return (state_yr[STATE_CODE], state_yr[YEAR])


class MultiKeyCollection(DataCollection):
    """
    DataCollection subclass that has multiple key fields.
    """

    SECONDARY_POS = 1

    def __init__(self, db_nm: str, collect_nm: str, key_fld: str = CODE,
                 secondary_key_fld: str = NAME, sort_fld: str = NAME,
                 sort_order=dbc.ASC, no_id=True):
        super().__init__(db_nm, collect_nm, key_fld=key_fld,
                         sort_fld=sort_fld, sort_order=sort_order, no_id=no_id)
        self.secondary_key_fld = secondary_key_fld
        self.flds_key = str(key_fld) + str(secondary_key_fld)

    def fetch_dict(self, filters=None):
        rec_list = self.fetch_list()
        return deepcopy(list_to_dict_multi_key(self.key_fld,
                                               self.secondary_key_fld,
                                               rec_list))

    def fetch_by_primary_key(self, key_val):
        rec_dict = self.fetch_dict()
        this_key_results = {}
        for key in rec_dict:
            if rec_dict[key][self.key_fld] == key_val:
                secondary_key_val = key[self.SECONDARY_POS]
                this_key_results[secondary_key_val] = rec_dict[key]
        return this_key_results

    def fetch_by_key(self, primary_key_val, secondary_key_val):
        recs = self.fetch_dict()
        return recs.get((primary_key_val, secondary_key_val))

    def exists(self, primary_key_val: str, secondary_key_val: str):
        """
        Is a record with this code already in the factor DB?
        Returns True if so, else False.
        """
        return self.fetch_by_key(primary_key_val,
                                 secondary_key_val) is not None

    def add(self, rec: dict, clear_cache=True):
        """
        Creates a new record.
        If a record already has the given key_val, raise ValueError.
        By default we just clear the cache but if it is large we might not
        want to do that.
        """
        primary_key_val = rec.get(self.key_fld, None)
        print(f'{primary_key_val=}')
        secondary_key_val = rec.get(self.secondary_key_fld, None)
        print(f'{secondary_key_val=}')
        if self.exists(primary_key_val, secondary_key_val):
            print('key exists')
            raise ValueError(f'Attempt to add an existing {primary_key_val=},'
                             f' {secondary_key_val=}')
        ret = dbc.insert_doc(self.db_nm, self.collect_nm, rec)
        print(f'Inserted record: {ret=}')
        if clear_cache:
            self.clear_cache()
        return ret

    def delete(self, primary_key_val, secondary_key_val, by_id: bool = False):
        """
        Deletes a record by key_val.
        If the key_val doesn't exist raises ValueError.
        Otherwise, return the DB result of the delete.
        """
        if not self.exists(primary_key_val, secondary_key_val):
            raise ValueError(f'Attempt to delete a non-existent'
                             f' {primary_key_val=}, {secondary_key_val=}.')
        if by_id:
            ret = dbc.del_by_id(self.db_nm, self.collect_nm, primary_key_val)
        else:
            ret = dbc.del_one(self.db_nm,
                              self.collect_nm,
                              {self.key_fld: primary_key_val,
                               self.secondary_key_fld: secondary_key_val})
        self.clear_cache()
        return ret


def needs_multikey_cache(fn, cache_nm, db_nm, collect_nm, key_fld=CODE,
                         secondary_key_fld: str = NAME, sort_fld=NAME,
                         no_id=True):
    """
    Should be used to decorate any function that uses MultiKeyCollection
    methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not MultiKeyCollection.is_registered(cache_nm):
            MultiKeyCollection(db_nm,
                               collect_nm,
                               key_fld=key_fld,
                               secondary_key_fld=secondary_key_fld,
                               sort_fld=sort_fld,
                               no_id=no_id)
        return fn(*args, **kwargs)
    return wrapper


def needs_st_yr_cache(fn):
    return needs_multikey_cache(fn, STATE_YR_COLLECT, STATE_YR_DB,
                                STATE_YR_COLLECT, key_fld=STATE_CODE,
                                secondary_key_fld=YEAR, sort_fld=STATE_CODE)


@needs_st_yr_cache
def fetch_list():
    """
    Fetch all states' annual data: returns a list.
    """
    return get_cache(STATE_YR_COLLECT).fetch_list()


@needs_st_yr_cache
def fetch_dict():
    return get_cache(STATE_YR_COLLECT).fetch_dict()


@needs_st_yr_cache
def fetch_by_state(state_code):
    return get_cache(STATE_YR_COLLECT).fetch_by_primary_key(state_code)


@needs_st_yr_cache
def fetch_by_key(state_code, year):
    return get_cache(STATE_YR_COLLECT).fetch_by_key(state_code, year)


def div_fields(flds, rpt, divisor):
    for fld in flds:
        rpt[fld] = rpt[fld] // divisor
    return rpt


def get_secur_amt(fld_val, fld_nm):
    if fld_nm in SECUR_PCTS:
        return fld_val * SECUR_PCTS[fld_nm]
    else:
        return 0


def get_secur_fld(fld):
    return DEBT_TO_SECUR_MAP.get(fld)


STATE_DEBT_RPT_FLDS = [AUTO_DEBT, CREDIT_CARD_DEBT, STUDENT_LOAN_DEBT]


def get_debt_flds():
    return STATE_DEBT_RPT_FLDS


def fill_secur_fld(fld, rec):
    secur_fld = get_secur_fld(fld)
    if secur_fld:
        rec[secur_fld] = round(get_secur_amt(rec[fld], fld), 2)


def create_rpt_rec(state_yr: dict, incl_flds, secur=True):
    rec = {}
    rec[STATE_CODE] = state_yr[STATE_CODE]
    rec[YEAR] = state_yr[YEAR]
    for fld in incl_flds:
        rec[fld] = state_yr[fld]
        if secur:
            fill_secur_fld(fld, rec)
    return rec


def init_rpt_rec(cite, units):
    return {
        CITE: cite,
        UNITS: units,
    }


def add_data(rpt, data):
    rpt[DATA] = data
    return rpt


def state_debt_rpt(state_code, year):
    rpt = init_rpt_rec(NY_FED, 'US dollars per household')
    state_yr = fetch_by_key(state_code, year)
    if not state_yr:
        return None
    else:
        return add_data(rpt,
                        create_rpt_rec(state_yr, get_debt_flds(), secur=True))


STATE_DELIQ_RPT_FLDS = [AUTO_DELINQ, CREDIT_CARD_DELINQ, STUDENT_LOAN_DELINQ, ]


def get_deliq_flds():
    return STATE_DELIQ_RPT_FLDS


def state_deliq_rpt(state_code, year):
    rpt = init_rpt_rec(NY_FED, 'Percentage of households')
    state_yr = fetch_by_key(state_code, year)
    if not state_yr:
        return None
    else:
        return add_data(rpt,
                        create_rpt_rec(state_yr,
                                       get_deliq_flds(), secur=False))


def state_Xbalance_rpt(flds, state_code, year, div_by_million=True):
    """
    Customer wants amount divided by one million.
    We leave the option of getting it raw with `div_by_million`.
    """
    rpt = init_rpt_rec(RECURSION, MILL_OF_US_DOLLARS)
    state_yr = fetch_by_key(state_code, year)
    if not state_yr:
        return None
    else:
        data = create_rpt_rec(state_yr, flds, secur=False)
        if div_by_million:
            data = div_fields(flds, data, 1000000)
        return add_data(rpt, data)


STATE_BALANCE_RPT_FLDS = [FHL_BALANCE, FNM_BALANCE, GNM_BALANCE, ]


def get_balance_flds():
    return STATE_BALANCE_RPT_FLDS


def state_balance_rpt(state_code, year, div_by_million=True):
    """
    Customer wants amount divided by one million.
    We leave the option of getting it raw with `div_by_million`.
    """
    return state_Xbalance_rpt(get_balance_flds(),
                              state_code,
                              year,
                              div_by_million=div_by_million)


STATE_RES_BALANCE_RPT_FLDS = [
    FHL_RES_BALANCE,
    FNM_RES_BALANCE,
    GNM_RES_BALANCE,
]


def get_res_balance_flds():
    return STATE_RES_BALANCE_RPT_FLDS


def state_res_balance_rpt(state_code, year, div_by_million=True):
    """
    Customer wants amount divided by one million.
    We leave the option of getting it raw with `div_by_million`.
    """
    return state_Xbalance_rpt(get_res_balance_flds(),
                              state_code,
                              year,
                              div_by_million=div_by_million)


STATE_MULTI_BALANCE_RPT_FLDS = [
    FHL_MULTI_BALANCE,
    FNM_MULTI_BALANCE,
    GNM_MULTI_BALANCE,
]


def get_multi_balance_flds():
    return STATE_MULTI_BALANCE_RPT_FLDS


def state_multi_balance_rpt(state_code, year, div_by_million=True):
    """
    Customer wants amount divided by one million.
    We leave the option of getting it raw with `div_by_million`.
    """
    return state_Xbalance_rpt(get_multi_balance_flds(),
                              state_code,
                              year,
                              div_by_million=div_by_million)


def state_yearly_rpt(state_code, flds, secur=True, key_fld=None):
    state_yrs = fetch_by_state(state_code)
    if not state_yrs:
        return None
    else:
        rpt = {}
        for year in state_yrs:
            state_yr = fetch_by_key(state_code, year)
            if key_fld and key_fld not in state_yr:
                continue
            rpt[year] = create_rpt_rec(state_yr, flds, secur=secur)
        return rpt


def state_yearly_debt_rpt(state_code):
    return state_yearly_rpt(state_code, get_debt_flds(), secur=True,
                            key_fld=AUTO_DEBT)


def state_yearly_deliq_rpt(state_code):
    return state_yearly_rpt(state_code, get_deliq_flds(), secur=False,
                            key_fld=AUTO_DELINQ)


@needs_st_yr_cache
def clear_cache():
    return get_cache(STATE_YR_COLLECT).clear_cache()


@needs_st_yr_cache
def add(state):
    return get_cache(STATE_YR_COLLECT).add(state)


@needs_st_yr_cache
def delete(code, year):
    return get_cache(STATE_YR_COLLECT).delete(code, year)


def main():
    """
    Run this as a program to see the output formats!
    """
    # print(fetch_by_state('AK'))
    # print(state_debt_rpt('AK', '2021'))
    # print(state_yearly_debt_rpt('AK'))
    # print(state_yearly_deliq_rpt('AK'))
    print(state_balance_rpt('AK', '2023'))
    print(state_res_balance_rpt('AK', '2023'))
    print(state_multi_balance_rpt('AK', '2023'))


if __name__ == '__main__':
    main()
