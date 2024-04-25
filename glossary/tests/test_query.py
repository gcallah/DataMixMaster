import pytest

import glossary.query as qry

TEST_ACRONYM = 'AAA'
TEST_TERM = 'Acronym'
TEST_SEC_TYPE = 'GEN'

TEST_ENTRY = {
    qry.ACRONYM: TEST_ACRONYM,
    qry.DEFINITION: 'An acronym is a new term made from 1st letters.',
    qry.TERM: TEST_TERM,
    qry.SEC_TYPE: TEST_SEC_TYPE,
}


def add_test_entry():
    return qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def del_test_entry():
    """
    Delete by term, since it is the unique key here.
    """
    return qry.delete(TEST_TERM, qry.TEST_GOOD_PHRASE)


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
    del_test_entry()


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


def test_search_by_acronym_exact(temp_entry):
    entries = qry.search_by_acronym(TEST_ACRONYM)
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_acronym_partial(temp_entry):
    """
    Search for a subset of a known acronym.
    """
    entries = qry.search_by_acronym(TEST_ACRONYM[0:1])
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_acronym_diff_case(temp_entry):
    lower_acro = TEST_ACRONYM.lower()
    entries = qry.search_by_acronym(lower_acro)
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_acronym_not_there():
    """
    Return should be empty dict.
    """
    assert len(qry.search_by_acronym('A_VERY_UNLIKELY_ACRONYM')) == 0


def test_search_by_term_exact(temp_entry):
    entries = qry.search_by_term(TEST_TERM)
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_term_partial(temp_entry):
    """
    Search for a subset of a known term.
    """
    entries = qry.search_by_term(TEST_TERM[0:1])
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_term_diff_case(temp_entry):
    lower_acro = TEST_TERM.lower()
    entries = qry.search_by_term(lower_acro)
    assert isinstance(entries, dict)
    assert len(entries) == 1


def test_search_by_term_not_there():
    """
    Return should be empty dict.
    """
    assert len(qry.search_by_term('A Very Unlikely Term')) == 0


def test_search_by_sec_type(temp_entry):
    """
    Return should be a non-empty dict.
    """
    assert len(qry.search_by_sec_type(TEST_SEC_TYPE)) > 0


def test_search_by_sec_type_not_there():
    """
    Return should be empty dict.
    """
    assert len(qry.search_by_sec_type('A Very Unlikely Sec Type')) == 0


def test_fetch_by_key(temp_entry):
    entry = qry.fetch_by_key(TEST_TERM)
    assert entry[qry.TERM] == TEST_TERM


def test_fetch_by_key_not_there():
    assert qry.fetch_by_key('A Very Unlikely Term') is None


def test_add():
    qry.clear_cache()
    qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(TEST_TERM) is not None
    del_test_entry()


def test_add_dup_term(temp_entry):
    with pytest.raises(ValueError):
        qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def test_update_entry(temp_entry):
    NEW_DEF = 'A new definition'
    update_dict = {qry.DEFINITION: NEW_DEF}
    assert qry.search_by_term(TEST_TERM)[TEST_TERM][qry.DEFINITION] != NEW_DEF
    qry.update(TEST_TERM, update_dict, qry.TEST_GOOD_PHRASE)
    assert qry.search_by_term(TEST_TERM)[TEST_TERM][qry.DEFINITION] == NEW_DEF


# we need test for a failed delete
def test_delete(new_entry):
    qry.delete(TEST_TERM, qry.TEST_GOOD_PHRASE)
    assert qry.fetch_by_key(TEST_TERM) is None
