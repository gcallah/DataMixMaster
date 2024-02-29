from copy import deepcopy

import backendcore.data.db_connect as dbc

import data.query as qry
from sfa.glossary.glossary_fields import (
    ACRONYM,
    DEFINITION,
    TERM,
)

SFA_DB = dbc.SFA_DB
GLOSSARY_COLLECT = 'glossary'

glossary_list = None
choices = None


def fetch_list():
    """
    Fetch all states: returns a list.
    """
    global glossary_list
    if not glossary_list:
        glossary_list = []
        db_nm = dbc.setup_connection(SFA_DB)
        glossary_list = dbc.fetch_all(db_nm, GLOSSARY_COLLECT, no_id=True,
                                      sort=dbc.ASC, sort_fld=ACRONYM)
    return deepcopy(glossary_list)


def get_choices():
    global choices
    if not choices:
        choices = qry.get_choices(fetch_list(), ACRONYM, TERM)
    return deepcopy(choices)


def add_term(acronym, term, definition):
    db_nm = dbc.setup_connection(SFA_DB)
    doc = {
        ACRONYM: acronym,
        TERM: term,
        DEFINITION: definition,
    }
    dbc.insert_doc(db_nm, GLOSSARY_COLLECT, doc=doc)


def get_term(acronym):
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.fetch_one(db_nm,
                         GLOSSARY_COLLECT,
                         filters={ACRONYM: acronym},
                         no_id=True)
