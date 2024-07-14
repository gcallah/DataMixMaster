"""
This is our interface to some people data.
"""
# You might need this import:
# import backendcore.data.db_connect as dbc

from common.constants import OBJ_ID_NM

from data.caching import needs_cache, get_cache

# import user_data.users as usrs

# import journal.people.roles as rls
from journal.people.fields import (  # noqa 401
    NAME,
    ROLES,
    USER_ID,
)

DB = 'journalDB'
COLLECT = 'people'


def needs_people_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=OBJ_ID_NM,
                       no_id=False)


def is_valid(code):
    people = fetch_dict()
    return code in people


@needs_people_cache
def fetch_list():
    """
    Fetch all people: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_people_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_people_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all people codes
    """
    choices = get_choices()
    return list(choices.keys())


@needs_people_cache
def fetch_by_key(_id):
    """
    Get a single entry by term.
    """
    return get_cache(COLLECT).fetch_by_key(_id)


@needs_people_cache
def select(name=None, role=None):
    """
    Select by name and/or role.
    """
    people = get_cache(COLLECT).fetch_dict()
    return people


TEST_ID = 'GC'

TEST_SAMPLE = {
    OBJ_ID_NM: TEST_ID,
    NAME: 'Region du Callahan le Magnifique',
}


@needs_people_cache
def add(people_dict):
    if not people_dict.get(NAME):
        raise ValueError('Every person must have a name.')
    if people_dict.get(USER_ID):
        # the user_id must actually be in the user collection
        pass
    return get_cache(COLLECT).add(people_dict)


@needs_people_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


@needs_people_cache
def update(code, update_dict):
    return get_cache(COLLECT).update(code, update_dict)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of people data module.")
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
