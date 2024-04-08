"""
Our Bibliography repo.
We are using the mongodb is as our unique key.
"""
from functools import wraps

import backendcore.data.db_connect as dbc

import data.query as qry
from data.auth import TEST_GOOD_PHRASE
from data.collection import DataCollection

from bibliography.fields import (
    AUTHORS,
    KEYWORDS,
    MONGO_ID,
    SEC_TYPE,
    TITLE,
    URL,
)

SFA_DB = dbc.SFA_DB
BIB_COLLECT = 'bibliography'

bib_collect = None


def needs_bib_collection(fn):
    """
    Should be used to decorate any function that uses matplotlib's pyplot.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        global bib_collect
        if not bib_collect:
            bib_collect = DataCollection(SFA_DB,
                                         BIB_COLLECT,
                                         no_id=False,
                                         sort_fld=TITLE,
                                         key_fld=MONGO_ID)
        return fn(*args, **kwargs)
    return wrapper


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def check_phrase(pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')


@needs_bib_collection
def clear_cache():
    global bib_collect
    return bib_collect.clear_cache()


@needs_bib_collection
def empty_cache():
    """
    For testing only!
    """
    global bib_collect
    return bib_collect.empty_cache()


@needs_bib_collection
def fetch_list() -> list:
    """
    Fetch all biblio entries: returns a list.
    """
    global bib_collect
    return bib_collect.fetch_list()


@needs_bib_collection
def fetch_dict() -> dict:
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global bib_collect
    return bib_collect.fetch_dict()


def format_for_disp(curr_dict) -> dict:
    """
    Turns the title portion of the dict into markdown with the url as a
    hyperlink.
    """
    for key in curr_dict:
        entry = curr_dict[key]
        url = entry.get(URL, None)
        if url:
            title = entry.get(TITLE, "")
            entry[TITLE] = f'[{title}]({url})'
    return curr_dict


@needs_bib_collection
def get_choices():
    """
    Needed for pick lists.
    """
    global bib_collect
    return bib_collect.get_choices()


def search_by_authors_keywords_title(authors: str = '',
                                     keywords: str = '',
                                     title: str = '',
                                     sec_type: list = []) -> list:
    """
    Makes a search based on authors, and title.
    Result is an intersection of the matching publications.
    """
    curr_dict = {}
    if sec_type:
        for sec in sec_type:
            new_dict = qry.fetch_by_fld_val(SEC_TYPE, sec, fetch_dict(), True)
            curr_dict.update(new_dict)
    else:
        curr_dict = fetch_dict()
    REGEX_FLDS_DICT = {
        AUTHORS: authors,
        KEYWORDS: keywords,
        TITLE: title,
    }
    return qry.regex_intersect_search(REGEX_FLDS_DICT, curr_dict)


@needs_bib_collection
def fetch_by_key(mongo_id):
    """
    Makes a search based on an exact MONGO_ID.
    Should only return a single entry.
    """
    global bib_collect
    return bib_collect.fetch_by_key(mongo_id)


def exists(title: str, authors: str):
    curr_list = fetch_list()
    for entry in curr_list:
        if (entry.get(AUTHORS) == authors) and (entry.get(TITLE) == title):
            return True
    return False


@needs_bib_collection
def add(entry, pass_phrase):
    """
    Add should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    global bib_collect
    check_phrase(pass_phrase)
    authors = entry.get(AUTHORS, None)
    title = entry.get(TITLE, None)
    if exists(title, authors):
        raise ValueError(f'Duplicate publication: {title=}; {authors=}')
    return bib_collect.add(entry)


@needs_bib_collection
def delete(mongo_id, pass_phrase):
    global bib_collect
    check_phrase(pass_phrase)
    ret = bib_collect.delete(mongo_id, by_id=True)
    return ret


@needs_bib_collection
def update(_id, update_dict, pass_phrase):
    global bib_collect
    check_phrase(pass_phrase)
    return bib_collect.update(_id, update_dict, by_id=True)


def main():
    print(search_by_authors_keywords_title('Fintor', 'wrong val', ''))


if __name__ == '__main__':
    main()
