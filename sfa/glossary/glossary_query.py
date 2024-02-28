import backendcore.data.db_connect as dbc

import sfa.glossary.glossary_fields as glfld
from sfa.glossary.glossary_fields import (
    ACRONYM,
    DEFINITION,
    TERM,
)

SFA_DB = dbc.SFA_DB
GLOSSARY_COLLECT = 'glossary'

def add_term(acronym, term, definition):
    db_nm = dbc.setup_connection(SFA_DB)
    doc = {
        ACRONYM: acronym,
        TERM: term,
        DEFINITION: definition,
    }
    dbc.insert_doc(db_nm, collect_nm=GLOSSARY_COLLECT, doc=doc)

def get_term(acronym):
    db_nm = dbc.setup_connection(SFA_DB)
    return dbc.fetch_one(db_nm, collect_nm=GLOSSARY_COLLECT,
                    filters={ACRONYM: acronym}, no_id=True)
