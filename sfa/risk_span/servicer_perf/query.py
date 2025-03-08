"""
This is our interface to some servicer_perf data.
"""
from functools import wraps

from backendcore.data.caching import (
    get_cache,
    is_registered,
)

from sfa.risk_span.common.rspan_cache import RiskSpanCollection

from sfa.risk_span.servicer_perf.fields import (
    OBJ_ID_NM,
    SERVICER,
)
import sfa.risk_span.servicer_perf.fields as flds

COLLECT = 'servicer_perf'
# the next two are for the tests
KEY_FLD = OBJ_ID_NM  # noqa 401
SORT_FLD = SERVICER  # noqa 401


def needs_serv_perf_cache(fn):
    """
    Should be used to decorate any function that uses DataCollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not is_registered(COLLECT):
            RiskSpanCollection(COLLECT, key_fld=OBJ_ID_NM, sort_fld=SERVICER)
        return fn(*args, **kwargs)
    return wrapper


def is_valid(code):
    servicer_perf = fetch_dict()
    return code in servicer_perf


@needs_serv_perf_cache
def fetch_list():
    """
    Fetch all sfa.servicer_perf: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_serv_perf_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_serv_perf_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all servicer_perf codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_serv_perf_cache
def fetch_by_key(_id):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(_id)


@needs_serv_perf_cache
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
    SERVICER: 'Test servicer',
    flds.AGENCY: 'Test agency',
    flds.COUPON: '2',
    flds.DATE: '2024-07-31',
}


@needs_serv_perf_cache
def add(servicer_perf_dict):
    return get_cache(COLLECT).add(servicer_perf_dict)


@needs_serv_perf_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_serv_perf_cache
def delete_many(filters={}):
    return get_cache(COLLECT).delete_many(filters)


@needs_serv_perf_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of servicer_perf data module.")
    print(f'{fetch_dict()=}')


if __name__ == '__main__':
    main()
