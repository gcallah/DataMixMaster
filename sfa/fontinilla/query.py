"""
This is our interface to some crt_indices data.
"""
from functools import wraps

from backendcore.common.constants import OBJ_ID_NM

from backendcore.data.caching import (
    can_do_math,
    DataCollection,
    get_cache,
    is_registered,
)

from sfa.fontinilla.fields import (  # noqa F401
    DAILY,
    DATE,
    EOD_INDEX,
    INDEX,
    OBJ_ID_NM,
    get_fld_names,
)

DB = 'sfaDB'
COLLECT = 'crt_indices'

PCT_CONVERSION = 100

PCT_FLDS = get_fld_names()
NOT_PCT_FLDS = [DATE, EOD_INDEX, INDEX, OBJ_ID_NM]
for col in NOT_PCT_FLDS:
    PCT_FLDS.remove(col)


class CrtIndexCollection(DataCollection):
    def __init__(self):
        super().__init__(DB, COLLECT, key_fld=OBJ_ID_NM,
                         sort_fld=DATE, no_id=False)
        self.post_fetch_called = False  # for testing

    def _post_fetch(self):
        self.post_fetch_called = True  # for testing
        for row in self.data_list:
            for fld in PCT_FLDS:
                if can_do_math(row, fld):
                    row[fld] *= PCT_CONVERSION
                    row[fld] = round(row[fld], 2)


def needs_crt_indices_cache(fn):
    """
    Should be used to decorate any function that uses DataCollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not is_registered(COLLECT):
            CrtIndexCollection()
        return fn(*args, **kwargs)
    return wrapper


@needs_crt_indices_cache
def fetch_list():
    """
    Fetch all sfa.fontinilla: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_crt_indices_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_crt_indices_cache
def fetch_by_key(db_id):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(db_id)


@needs_crt_indices_cache
def fetch_by_index(index: str) -> dict:
    return get_cache(COLLECT).fetch_by_fld_val(INDEX, index)


def fetch_time_series(index: str, field: str) -> dict:
    time_series = {}
    all_recs = fetch_list()
    for rec in all_recs:
        if rec.get(INDEX) == index:
            if field in rec:
                date = rec.get(DATE)
                if date:
                    time_series[date] = {
                        field: rec[field]
                    }
    return time_series


TEST_DATE = '2024-09-20'
TEST_INDEX = 'Index du Callahan le Magnifique'
TEST_FIELD = DAILY

TEST_INDEX_VALS = {
    DATE: TEST_DATE,
    INDEX: TEST_INDEX,
    TEST_FIELD: 2354.22,
}


"""
The following are for testing.
"""


@needs_crt_indices_cache
def add(crt_indices_dict):
    return get_cache(COLLECT).add(crt_indices_dict)


@needs_crt_indices_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_crt_indices_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of crt_indices data module.")
    print(f'{fetch_dict()=}')
    return 0


if __name__ == '__main__':
    main()
