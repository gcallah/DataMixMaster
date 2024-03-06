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

glossary_list = None
choices = None
db_nm = None


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def clear_cache():
    global glossary_list
    glossary_list = None


def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    global glossary_list
    global db_nm
    if not glossary_list:
        glossary_list = []
        db_nm = dbc.setup_connection(SFA_DB)
        glossary_list = dbc.fetch_all(db_nm, GLOSS_COLLECT, no_id=True,
                                      sort=dbc.ASC, sort_fld=ACRONYM)
    return deepcopy(glossary_list)


def refresh():
    """
    Force a new read from the DB.
    """
    global glossary_list
    glossary_list = None
    return fetch_list()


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
    Add should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    global db_nm
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    term = get_by_term(entry[TERM])
    if term:
        raise ValueError(f'Duplicate term: {term}')
    ret = dbc.insert_doc(db_nm, GLOSS_COLLECT, doc=entry)
    refresh()
    return ret


def delete(term, pass_phrase):
    """
    Delete should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.del_one(db_nm, GLOSS_COLLECT, {TERM: term})
    refresh()
    return ret


def get_by_acronym(acronym):
    entries = fetch_list()
    for entry in entries:
        if entry[ACRONYM] == acronym:
            return entry
    return None


def get_by_term(term):
    entries = fetch_list()
    for entry in entries:
        if entry[TERM] == term:
            return entry
    return None
