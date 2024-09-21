"""
This is our interface to some crt_indices data.
"""
from backendcore.common.constants import OBJ_ID_NM

from backendcore.data.caching import needs_cache, get_cache

from sfa.fontinilla.fields import (  # noqa F401
    DATE,
    INDEX,
)

DB = 'testDB'  # dbc.someDB
COLLECT = 'Crt_indices'


def needs_crt_indices_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT,
                       key_fld=OBJ_ID_NM, no_id=False)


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
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all crt_indices codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_crt_indices_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(term)


TEST_DATE = '2024-09-20'

TEST_SAMPLE = {
    DATE: TEST_DATE,
    INDEX: 'Index du Callahan le Magnifique',
}


@needs_crt_indices_cache
def add(crt_indices_dict, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).add(crt_indices_dict)


@needs_crt_indices_cache
def delete(reg_code, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).delete(reg_code)


@needs_crt_indices_cache
def update(code, update_dict, pass_phrase):
    # if not is_valid_phrase(pass_phrase):
    #     raise ValueError('Bad pass phrase.')
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of crt_indices data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
