"""
This is our interface to some gross_issuance data.
"""
from functools import wraps

from backendcore.data.caching import (
    get_cache,
    is_registered,
)

from sfa.risk_span.common.rspan_cache import RiskSpanCollection

from sfa.risk_span.gross_issuance.fields import (
    OBJ_ID_NM,
    AGENCY,
)
import sfa.risk_span.gross_issuance.fields as flds

DB = 'sfaDB'  # dbc.someDB
COLLECT = 'gross_issuance'
# the next two are for the tests
KEY_FLD = OBJ_ID_NM  # noqa 401
SORT_FLD = AGENCY  # noqa 401


def needs_gross_issuance_cache(fn):
    """
    Should be used to decorate any function that uses DataCollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not is_registered(COLLECT):
            RiskSpanCollection(COLLECT, key_fld=OBJ_ID_NM, sort_fld=AGENCY)
        return fn(*args, **kwargs)
    return wrapper


def is_valid(code):
    gross_issuance = fetch_dict()
    return code in gross_issuance


@needs_gross_issuance_cache
def fetch_list():
    """
    Fetch all sfa.gross_issuance: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_gross_issuance_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_gross_issuance_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all gross_issuance codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_gross_issuance_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(term)


@needs_gross_issuance_cache
def fetch_by_fields(params):
    init_dict = fetch_dict()
    if not params:
        return init_dict
    final_dict = {}
    for key, entry in init_dict.items():
        to_add = True
        for param_key in params:
            if str(entry[param_key]) not in params[param_key]:
                to_add = False
        if to_add:
            final_dict[key] = entry
    return final_dict


TEST_KEY_FLD = '123123'

TEST_SAMPLE = {
    OBJ_ID_NM: TEST_KEY_FLD,
    flds.ORIGINAL_UPB: 13,
    flds.AGENCY: 'Test agency',
    flds.POOL_AGE: '1',
    flds.COUPON: '2',
    flds.DATE: '2024-07-31',
}


@needs_gross_issuance_cache
def add(gross_issuance_dict):
    return get_cache(COLLECT).add(gross_issuance_dict)


@needs_gross_issuance_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_gross_issuance_cache
def delete_many(filters={}):
    return get_cache(COLLECT).delete_many(filters)


@needs_gross_issuance_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of gross_issuance data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
