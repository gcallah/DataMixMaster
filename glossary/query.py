"""
Our glossary repo.
This module assumes that there is only one entry per term.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc

import data.query as qry
from data.auth import TEST_GOOD_PHRASE

from glossary.fields import (  # noqa 401
    ACRONYM,
    DEFINITION,
    TERM,
)

SFA_DB = dbc.SFA_DB
GLOSS_COLLECT = 'glossary'

gloss_list = None
gloss_dict = None
choices = None
db_nm = None


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def clear_cache():
    global gloss_list
    gloss_list = None
    global gloss_dict
    gloss_dict = None


def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    global gloss_list
    global db_nm
    if not gloss_list:
        gloss_list = []
        db_nm = dbc.setup_connection(SFA_DB)
        gloss_list = dbc.fetch_all(db_nm, GLOSS_COLLECT, no_id=True,
                                   sort=dbc.ASC, sort_fld=TERM)
    return deepcopy(gloss_list)


def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global gloss_dict
    if not gloss_dict:
        gloss_dict = qry.list_to_dict(TERM, fetch_list())
    return deepcopy(gloss_dict)


def get_choices():
    """
    Don't know if we need this one! Won't test for the moment.
    """
    global choices
    if not choices:
        choices = qry.get_choices(fetch_list(), ACRONYM, TERM)
    return deepcopy(choices)


def add(entry, pass_phrase):
    """
    Add should be rare so we just refresh the cache.
    We can make this more efficient later if needed.
    """
    global db_nm
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    term = fetch_by_key(entry[TERM])
    if term:
        raise ValueError(f'Duplicate term: {term}')
    ret = dbc.insert_doc(db_nm, GLOSS_COLLECT, doc=entry)
    clear_cache()
    return ret


def delete(term, pass_phrase):
    """
    Delete should be rare so we just refresh the cache.
    We can make this more efficient later if needed.
    """
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    if not term:
        raise ValueError('No term provided.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.del_one(db_nm, GLOSS_COLLECT, {TERM: term})
    clear_cache()
    return ret


def edit(term_to_edit, update_dict, pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    if not term_to_edit:
        raise ValueError('No term provided.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.update_doc(db_nm,
                         GLOSS_COLLECT,
                         {TERM: term_to_edit},
                         update_dict)
    clear_cache()
    return dbc.update_success(ret)


def search_by_acronym(acronym):
    return qry.regex_search(ACRONYM, acronym, fetch_dict())


def search_by_term(term):
    return qry.regex_search(TERM, term, fetch_dict())


def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    entries = fetch_dict()
    return entries.get(term, None)


def main():
    print(search_by_acronym('MBS'))


if __name__ == '__main__':
    main()
