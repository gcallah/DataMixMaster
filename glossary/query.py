"""
Our glossary repo.
This module assumes that there is only one entry per term.
"""

import backendcore.data.query as qry
from backendcore.data.caching import needs_cache, get_cache

from lib_common.shared_flds import PCREDIT_DB

from glossary.fields import (  # noqa 401
    ACRONYM,
    DEFINITION,
    TERM,
)

GLOSS_DB = PCREDIT_DB
GLOSS_COLLECT = 'glossary'


def needs_gloss_cache(fn):
    """
    Should be used to decorate any function that uses datacollection methods.
    """
    return needs_cache(fn, GLOSS_COLLECT, GLOSS_DB,
                       GLOSS_COLLECT, key_fld=TERM)


@needs_gloss_cache
def clear_cache():
    return get_cache(GLOSS_COLLECT).clear_cache()


@needs_gloss_cache
def fetch_list():
    """
    Fetch all glossary entries: returns a list.
    """
    return get_cache(GLOSS_COLLECT).fetch_list()


@needs_gloss_cache
def fetch_dict():
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    return get_cache(GLOSS_COLLECT).fetch_dict()


@needs_gloss_cache
def add(entry):
    return get_cache(GLOSS_COLLECT).add(entry)


@needs_gloss_cache
def delete(term):
    return get_cache(GLOSS_COLLECT).delete(term)


@needs_gloss_cache
def update(term, update_dict):
    return get_cache(GLOSS_COLLECT).update(term, update_dict)


def search_by_acronym(acronym):
    recs = qry.regex_search(ACRONYM, acronym, fetch_dict())
    return recs


def search_by_term(term):
    return qry.regex_search(TERM, term, fetch_dict())


@needs_gloss_cache
def fetch_by_key(term):
    """
    Get a single entry by term.
    """
    return get_cache(GLOSS_COLLECT).fetch_by_key(term)


def main():
    print('\n\n*********\nSearch by acronym:')
    print(search_by_acronym('MBS'))


if __name__ == '__main__':
    main()
