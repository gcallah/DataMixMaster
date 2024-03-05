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


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    global glossary_list
    if not glossary_list:
        glossary_list = []
        db_nm = dbc.setup_connection(SFA_DB)
        glossary_list = dbc.fetch_all(db_nm, GLOSS_COLLECT, no_id=True,
                                      sort=dbc.ASC, sort_fld=ACRONYM)
    return deepcopy(glossary_list)


def get_choices():
    """
    Don't know if we need this one! Won't test for the moment.
    """
    global choices
    if not choices:
        choices = qry.get_choices(fetch_list(), ACRONYM, TERM)
    return deepcopy(choices)


def add(entry, pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.insert_doc(db_nm, GLOSS_COLLECT, doc=entry)


def delete(term, pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.del_one(db_nm, GLOSS_COLLECT, {TERM: term})


def get_by_acronym(acronym):
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.fetch_one(db_nm,
                         GLOSS_COLLECT,
                         filters={ACRONYM: acronym},
                         no_id=True)


def get_by_term(term):
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.fetch_one(db_nm,
                         GLOSS_COLLECT,
                         filters={TERM: term},
                         no_id=True)
