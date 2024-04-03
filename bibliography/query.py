"""
Our Bibliography repo.
We are using the mongodb is as our unique key.
"""
from copy import deepcopy

import backendcore.data.db_connect as dbc

import data.query as qry
from data.auth import TEST_GOOD_PHRASE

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

bib_list = None
bib_dict = None
choices = None
db_nm = None


def is_valid_phrase(pass_phrase):
    return pass_phrase == TEST_GOOD_PHRASE


def clear_cache():
    global bib_list
    bib_list = None
    global bib_dict
    bib_dict = None


def fetch_list() -> list:
    """
    Fetch all bibary entries: returns a list.
    """
    global bib_list
    global db_nm
    if not bib_list:
        bib_list = []
        db_nm = dbc.setup_connection(SFA_DB)
        bib_list = dbc.fetch_all(db_nm, BIB_COLLECT, no_id=False,
                                 sort=dbc.ASC, sort_fld=TITLE)
    return deepcopy(bib_list)


def fetch_dict() -> dict:
    """
    Sometimes it is more convenient to have a dictionary
    than a list!
    """
    global bib_dict
    if not bib_dict:
        bib_dict = qry.list_to_dict(MONGO_ID, fetch_list())
    return deepcopy(bib_dict)


def format_for_disp(bib_dict) -> dict:
    """
    Turns the title portion of the dict into markdown with the url as a
    hyperlink.
    """
    curr_dict = deepcopy(bib_dict)
    for key in curr_dict:
        entry = curr_dict[key]
        url = entry.get(URL, None)
        if url:
            title = entry.get(TITLE, "")
            entry[TITLE] = f'[{title}]({url})'
    return curr_dict


def get_choices():
    """
    Don't know if we need this one! Won't test for the moment.
    """
    global choices
    if not choices:
        choices = qry.get_choices(fetch_list(), MONGO_ID, TITLE)
    return deepcopy(choices)


def search_by_authors_keywords_title(
    authors: str = "", keywords: str = "", title: str = "", sec_type: list = []
) -> list:
    """
    Makes a search based on authors, keywords, and title.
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


def search_by_id(mongo_id):
    """
    Makes a search based on an exact MONGO_ID.
    Should only return a single entry.
    """
    return fetch_dict().get(mongo_id, None)


def add(entry, pass_phrase):
    """
    Add should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    clear_cache()
    global db_nm
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    authors = entry.get(AUTHORS, None)
    keywords = entry.get(KEYWORDS, None)
    title = entry.get(TITLE, None)
    pub = search_by_authors_keywords_title(authors, keywords, title)
    if pub:
        raise ValueError(f'Duplicate publication: {pub}')
    ret = dbc.insert_doc(db_nm, BIB_COLLECT, doc=entry)
    clear_cache()
    return ret


def delete(mongo_id, pass_phrase):
    """
    Delete should be rare so we just refresh the list.
    We can make this more efficient later.
    """
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.del_by_id(db_nm, BIB_COLLECT, mongo_id)
    clear_cache()
    return dbc.delete_success(ret)


def delete_by_title(title: str, pass_phrase: str):
    """
    Only deletes exact title match
    """
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.del_one(db_nm, BIB_COLLECT, {TITLE: title})
    clear_cache()
    return dbc.delete_success(ret)


def edit(id_to_edit, update_dict, pass_phrase):
    if not is_valid_phrase(pass_phrase):
        raise ValueError('Bad pass phrase.')
    if not id_to_edit:
        raise ValueError('No term provided.')
    db_nm = dbc.setup_connection(SFA_DB)
    ret = dbc.update_doc(db_nm,
                         BIB_COLLECT,
                         dbc.create_id_filter(id_to_edit),
                         update_dict)
    clear_cache()
    return dbc.update_success(ret)


def main():
    print(search_by_authors_keywords_title('Fintor', 'wrong val', ''))


if __name__ == '__main__':
    main()
