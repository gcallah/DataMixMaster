import pytest

import bibliography.query as qry

TEST_TITLE = 'The Title'
TEST_AUTHORS = 'Morgoth'
TEST_KEYWORDS = 'first, second'
TEST_URL = 'www.test.com'
EXPECTED_TITLE = f'[{TEST_TITLE}]({TEST_URL})'

TEST_ENTRY = {
    qry.TITLE: TEST_TITLE,
    qry.AUTHORS: TEST_AUTHORS,
    qry.KEYWORDS: TEST_KEYWORDS,
    qry.BIBLIO_URL: TEST_URL,
}

def add_test_entry():
    return qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def del_test_entry(mongo_id):
    """
    Delete by term, since it is the unique key here.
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


def test_pre_del():
    del_test_entry('65f081c8c51deeaf967eb94a')
    assert True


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


def test_search_by_keywordss(temp_entry):
    ret = qry.search_by_authors_keywords_title(keywords=TEST_KEYWORDS)
    assert len(ret) == 1


def test_search_by_keywords_not_there(temp_entry):
    ret = qry.search_by_authors_keywords_title(keywords='fake keywords')
    assert len(ret) == 0


def test_delete_by_title(new_entry):
    qry.delete_by_title(TEST_TITLE, qry.TEST_GOOD_PHRASE)
    assert len(qry.search_by_authors_keywords_title(title=TEST_TITLE)) is 0


def test_format_for_disp():
    TEST = 'test'
    resp = qry.format_for_disp({TEST: TEST_ENTRY})
    assert resp[TEST].get(qry.TITLE, None) == EXPECTED_TITLE


def test_edit_entry(temp_entry):
    NEW_TITLE = 'A new title'
    update_dict = {qry.TITLE: NEW_TITLE}
    mongo_id = temp_entry
    assert qry.search_by_id(mongo_id)[qry.TITLE] != NEW_TITLE
    ret = qry.edit(mongo_id, update_dict, qry.TEST_GOOD_PHRASE)
    assert qry.search_by_id(mongo_id)[qry.TITLE] == NEW_TITLE

