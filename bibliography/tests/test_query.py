import pytest

from copy import deepcopy

import backendcore.data.db_connect as dbc

import bibliography.query as qry

TEST_TITLE = 'The Title'
TEST_AUTHORS = 'Morgoth'
TEST_KEYWORDS = 'first, second'
TEST_URL = 'www.test.com'
TEST_SEC_TYPE = 'TEST'
EXPECTED_TITLE = f'[{TEST_TITLE}]({TEST_URL})'

TEST_ENTRY = {
    qry.TITLE: TEST_TITLE,
    qry.AUTHORS: TEST_AUTHORS,
    qry.KEYWORDS: TEST_KEYWORDS,
    qry.URL: TEST_URL,
    qry.SEC_TYPE: TEST_SEC_TYPE,
}

def add_test_entry():
    return qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def del_test_entry(mongo_id):
    """
    Delete by id, since it is the unique key here.
    """
    return qry.delete(mongo_id, qry.TEST_GOOD_PHRASE)


@pytest.fixture(scope='function')
def new_entry():
    """
    Creates a entry, but does not delete it after test runs.
    """
    return add_test_entry()


@pytest.fixture(scope='function')
def temp_entry():
    """
    Creates a entry, then deletes it after test runs.
    """
    ret = add_test_entry()
    yield ret
    del_test_entry(ret)


def test_is_valid_phrase():
    assert qry.is_valid_phrase(qry.TEST_GOOD_PHRASE)


def test_is_not_valid_phrase():
    assert not qry.is_valid_phrase('Not the right phrase!')


def test_fetch_list(temp_entry):
    gloss = qry.fetch_list()
    assert isinstance(gloss, list)
    assert len(gloss) > 0


def test_fetch_dict(temp_entry):
    gloss = qry.fetch_dict()
    assert isinstance(gloss, dict)
    assert len(gloss) > 0


def test_delete_term(new_entry):
    del_ret = qry.delete(new_entry, qry.TEST_GOOD_PHRASE)
    assert dbc.delete_success(del_ret) == True
    ret = qry.search_by_authors_keywords_title(title=TEST_TITLE)
    assert len(ret) == 0


def test_delete_term_bad_pass(temp_entry):
    with pytest.raises(ValueError):
        del_ret = qry.delete(temp_entry, 'wrong_phrase')


def test_add_term():
    _id = qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(_id) is not None
    qry.delete(_id, qry.TEST_GOOD_PHRASE)


def test_add_term_bad_pass():
    with pytest.raises(ValueError):
        qry.add(TEST_ENTRY, 'fake password')


def test_add_dup_term(temp_entry):
    with pytest.raises(ValueError):
        qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def test_search_by_title(temp_entry):
    ret = qry.search_by_authors_keywords_title(title=TEST_TITLE)
    assert len(ret) == 1


def test_search_by_title_not_there(temp_entry):
    ret = qry.search_by_authors_keywords_title(title='fake title')
    assert len(ret) == 0


def test_search_by_authors(temp_entry):
    ret = qry.search_by_authors_keywords_title(authors=TEST_AUTHORS)
    assert len(ret) == 1


def test_search_by_authors_not_there(temp_entry):
    ret = qry.search_by_authors_keywords_title(authors='fake authors')
    assert len(ret) == 0


def test_search_by_keywords(temp_entry):
    ret = qry.search_by_authors_keywords_title(keywords=TEST_KEYWORDS)
    assert len(ret) == 1


def test_search_by_keywords_not_there(temp_entry):
    ret = qry.search_by_authors_keywords_title(keywords='fake keywords')
    assert len(ret) == 0


def test_search_by_sec_type(temp_entry):
    ret = qry.search_by_authors_keywords_title(sec_type=[TEST_SEC_TYPE])
    assert len(ret) == 1


def test_format_for_disp():
    TEST = 'test'
    # make a deepcopy so we don't mess with other tests
    resp = qry.format_for_disp({TEST: deepcopy(TEST_ENTRY)})
    assert resp[TEST].get(qry.TITLE, None) == EXPECTED_TITLE


def test_update(temp_entry):
    NEW_TITLE = 'A new title'
    update_dict = {qry.TITLE: NEW_TITLE}
    mongo_id = temp_entry
    assert qry.fetch_by_key(mongo_id)[qry.TITLE] != NEW_TITLE
    ret = qry.update(mongo_id, update_dict, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(mongo_id)[qry.TITLE] == NEW_TITLE

