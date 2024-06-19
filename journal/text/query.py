"""
This is our interface to our us text data.
We never expect our users to add or delete texts,
so we make no provisions for that.
"""
# import backendcore.data.db_connect as dbc

from data.caching import needs_cache, get_cache

from journal.text.fields import (
    OBJ_ID_NM,
    TEXT,
    TITLE,
)

DB = 'journalDB'
COLLECT = 'texts'


def needs_text_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, COLLECT, DB, COLLECT, key_fld=OBJ_ID_NM,
                       sort_fld=TITLE, no_id=False)


def is_valid(code):
    texts = fetch_dict()
    return code in texts


@needs_text_cache
def fetch_list():
    """
    Fetch all texts: returns a list
    """
    return get_cache(COLLECT).fetch_list()


@needs_text_cache
def fetch_dict():
    return get_cache(COLLECT).fetch_dict()


@needs_text_cache
def get_choices():
    return get_cache(COLLECT).get_choices()


def fetch_codes():
    """
    Fetch all text codes
    """
    choices = get_choices()
    return list(choices.keys())


TEST_TEXT = {
    TITLE: 'Region du Callahan le Magnifique',
    TEXT: 'Region du Callahan le Magnifique',
}


@needs_text_cache
def add(text_dict):
    return get_cache(COLLECT).add(text_dict)


@needs_text_cache
def delete(reg_code):
    return get_cache(COLLECT).delete(reg_code)


def main():
    """
    Run this as a program to see the output formats!
    """
    print("Interactive test of text data module.")
    print(f'{fetch_list()=}')
    print(f'{fetch_codes()=}')
    print(f'{get_choices()=}')


if __name__ == '__main__':
    main()
