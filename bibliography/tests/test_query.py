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


@pytest.mark.skip
def test_search_by_acronym_exact(temp_entry):
    entries = qry.search_by_acronym(TEST_ACRONYM)
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_acronym_partial(temp_entry):
    """
    Search for a subset of a known acronym.
    """
    entries = qry.search_by_acronym(TEST_ACRONYM[0:1])
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_acronym_diff_case(temp_entry):
    lower_acro = TEST_ACRONYM.lower()
    entries = qry.search_by_acronym(lower_acro)
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_acronym_not_there():
    """
    Return should be empty dict.
    """
    assert len(qry.search_by_acronym('A_VERY_UNLIKELY_ACRONYM')) == 0


@pytest.mark.skip
def test_search_by_term_exact(temp_entry):
    entries = qry.search_by_term(TEST_TERM)
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_term_partial(temp_entry):
    """
    Search for a subset of a known term.
    """
    entries = qry.search_by_term(TEST_TERM[0:1])
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_term_diff_case(temp_entry):
    lower_acro = TEST_TERM.lower()
    entries = qry.search_by_term(lower_acro)
    assert isinstance(entries, dict)
    assert len(entries) == 1


@pytest.mark.skip
def test_search_by_term_not_there():
    """
    Return should be empty dict.
    """
    assert len(qry.search_by_term('A_VERY_UNLIKELY_TERM')) == 0


@pytest.mark.skip
def test_fetch_by_key(temp_entry):
    entry = qry.fetch_by_key(TEST_TERM)
    assert entry[qry.TERM] == TEST_TERM


@pytest.mark.skip
def test_fetch_by_key_not_there():
    assert qry.fetch_by_key('A Very Unlikely Term') is None


@pytest.mark.skip
def test_add():
    qry.clear_cache()
    ret = qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(TEST_TERM) is not None
    del_test_entry(ret)


def test_add_dup_term(temp_entry):
    with pytest.raises(ValueError):
        qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


@pytest.mark.skip
def test_delete(new_entry):
    qry.delete(TEST_TERM, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(TEST_TERM) is None


def test_format_for_disp():
    TEST = 'test'
    resp = qry.format_for_disp({TEST: TEST_ENTRY})
    assert resp[TEST].get(qry.TITLE, None) == EXPECTED_TITLE

