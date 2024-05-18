"""
Our glossary repo.
This module assumes that there is only one entry per term.
"""
import backendcore.data.db_connect as dbc

import data.query as qry
from data.collection import needs_collection

from security.auth import TEST_GOOD_PHRASE

from glossary.fields import (  # noqa 401
    ACRONYM,
    DEFINITION,
    SEC_TYPE,
    TERM,
)

SFA_DB = dbc.SFA_DB
GLOSS_COLLECT = 'glossary'

gloss_cache = None
GLOSS_CACHE_NM = 'gloss_cache'


def needs_gloss_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_collection(fn, globals(), GLOSS_CACHE_NM, SFA_DB,
                            GLOSS_COLLECT, key_fld=TERM)


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


@needs_gloss_cache
def clear_cache():
    global gloss_cache
    return gloss_cache.clear_cache()


@needs_gloss_cache
def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    global gloss_cache
    return gloss_cache.fetch_list()


@needs_gloss_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global gloss_cache
    return gloss_cache.fetch_dict()


@needs_gloss_cache
def add(entry, pass_phrase):
    global gloss_cache
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_cache.add(entry)


@needs_gloss_cache
def delete(term, pass_phrase):
    global gloss_cache
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_cache.delete(term)


@needs_gloss_cache
def update(term, update_dict, pass_phrase):
    global gloss_cache
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_cache.update(term, update_dict)


def search_by_acronym(acronym):
    recs = qry.regex_search(ACRONYM, acronym, fetch_dict())
    print(f'{recs=}')
    return recs


def search_by_term(term):
    return qry.regex_search(TERM, term, fetch_dict())


def search_by_sec_type(sec_type):
    return qry.fetch_by_fld_val(SEC_TYPE, sec_type, fetch_dict())


@needs_gloss_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    global gloss_cache
    return gloss_cache.fetch_by_key(term)


def main():
    print('\n\n*********\nSearch by acronym:')
    print(search_by_acronym('MBS'))
    print('\n\n*********\nSearch by sec_type:')
    print(search_by_sec_type('RMBS'))


if __name__ == '__main__':
    main()
