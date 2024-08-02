"""
Our Bibliography repo.
We are using the mongodb is as our unique key.
"""
import backendcore.data.db_connect as dbc
import backendcore.data.query as qry
from backendcore.data.caching import needs_cache, get_cache
from backendcore.security.feature_password import TEST_GOOD_PHRASE

from bibliography.fields import (
    AUTHORS,
    KEYWORDS,
    OBJ_ID_NM,
    SEC_TYPE,
    TITLE,
    URL,
)

BIB_DB = dbc.SFA_DB
BIB_COLLECT = 'bibliography'


def needs_bib_cache(fn):
    """
    Should be used to decorate any function that uses the biblio cache.
    """
    return needs_cache(fn, BIB_COLLECT, BIB_DB, BIB_COLLECT,
                       no_id=False, sort_fld=TITLE, key_fld=OBJ_ID_NM)


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def check_phrase(pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')


@needs_bib_cache
def clear_cache():
    return get_cache(BIB_COLLECT).clear_cache()


@needs_bib_cache
def empty_cache():
    """
    For testing only!
    """
    return get_cache(BIB_COLLECT).empty_cache()


@needs_bib_cache
def fetch_list() -> list:
    """
    Fetch all biblio entries: returns a list.
    """
    return get_cache(BIB_COLLECT).fetch_list()


@needs_bib_cache
def fetch_dict() -> dict:
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    return get_cache(BIB_COLLECT).fetch_dict()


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


@needs_bib_cache
def get_choices():
    """
    Needed for pick lists.
    """
    return get_cache(BIB_COLLECT).get_choices()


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


@needs_bib_cache
def fetch_by_key(mongo_id):
    """
    Makes a search based on an exact OBJ_ID_NM.
    Should only return a single entry.
    """
    return get_cache(BIB_COLLECT).fetch_by_key(mongo_id)


def exists(title: str, authors: str):
    curr_list = fetch_list()
    for entry in curr_list:
        if (entry.get(AUTHORS) == authors) and (entry.get(TITLE) == title):
            return True
    return False


@needs_bib_cache
def add(entry, pass_phrase):
    """
    Add should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    check_phrase(pass_phrase)
    authors = entry.get(AUTHORS, None)
    title = entry.get(TITLE, None)
    if exists(title, authors):
        raise ValueError(f'Duplicate publication: {title=}; {authors=}')
    return get_cache(BIB_COLLECT).add(entry)


@needs_bib_cache
def delete(mongo_id, pass_phrase):
    check_phrase(pass_phrase)
    ret = get_cache(BIB_COLLECT).delete(mongo_id, by_id=True)
    return ret


@needs_bib_cache
def update(_id, update_dict, pass_phrase):
    check_phrase(pass_phrase)
    return get_cache(BIB_COLLECT).update(_id, update_dict, by_id=True)


def main():
    print(search_by_authors_keywords_title('Fintor', 'wrong val', ''))


if __name__ == '__main__':
    main()
