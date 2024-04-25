"""
Our glossary repo.
This module assumes that there is only one entry per term.
"""
from functools import wraps

import backendcore.data.db_connect as dbc

import data.query as qry
from data.auth import TEST_GOOD_PHRASE
from data.collection import DataCollection

from glossary.fields import (  # noqa 401
    ACRONYM,
    DEFINITION,
    SEC_TYPE,
    TERM,
)

SFA_DB = dbc.SFA_DB
GLOSS_COLLECT = 'glossary'

gloss_collect = None


def needs_gloss_collection(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        global gloss_collect
        if not gloss_collect:
            gloss_collect = DataCollection(SFA_DB,
                                           GLOSS_COLLECT,
                                           key_fld=TERM)
        return fn(*args, **kwargs)
    return wrapper


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


@needs_gloss_collection
def clear_cache():
    global gloss_collect
    return gloss_collect.clear_cache()


@needs_gloss_collection
def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    global gloss_collect
    return gloss_collect.fetch_list()


@needs_gloss_collection
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global gloss_collect
    return gloss_collect.fetch_dict()


@needs_gloss_collection
def get_choices():
    """
    Don't know if we need this one! Won't test for the moment.
    """
    global gloss_collect
    return gloss_collect.get_choices()


@needs_gloss_collection
def add(entry, pass_phrase):
    global gloss_collect
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_collect.add(entry)


@needs_gloss_collection
def delete(term, pass_phrase):
    global gloss_collect
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_collect.delete(term)


@needs_gloss_collection
def update(term, update_dict, pass_phrase):
    global gloss_collect
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    return gloss_collect.update(term, update_dict)


def search_by_acronym(acronym):
    return qry.regex_search(ACRONYM, acronym, fetch_dict())


def search_by_term(term):
    return qry.regex_search(TERM, term, fetch_dict())


def search_by_sec_type(sec_type):
    return qry.fetch_by_fld_val(SEC_TYPE, sec_type, fetch_dict())


@needs_gloss_collection
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    global gloss_collect
    return gloss_collect.fetch_by_key(term)


def main():
    print('\n\n*********\nSearch by acronym:')
    print(search_by_acronym('MBS'))
    print('\n\n*********\nSearch by sec_type:')
    print(search_by_sec_type('RMBS'))


if __name__ == '__main__':
    main()
