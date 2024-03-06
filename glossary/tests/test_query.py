import pytest

import glossary.query as qry

TEST_ACRONYM = 'A'
TEST_TERM = 'Acronym'

TEST_ENTRY = {
    qry.ACRONYM: TEST_ACRONYM,
    qry.DEFINITION: 'An acronym is a new term made from 1st letters.',
    qry.TERM: TEST_TERM,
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


def test_get_by_acronym(temp_entry):
    entry = qry.get_by_acronym(TEST_ACRONYM)
    assert entry[qry.ACRONYM] == TEST_ACRONYM


def test_get_by_acronym_not_there():
    assert qry.get_by_acronym('A_VERY_UNLIKELY_ACRONYM') is None


def test_get_by_term(temp_entry):
    entry = qry.get_by_term(TEST_TERM)
    assert entry[qry.TERM] == TEST_TERM


def test_get_by_term_not_there():
    assert qry.get_by_term('A Very Unlikely Term') is None


def test_add():
    qry.clear_cache()
    qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)
    assert qry.get_by_term(TEST_TERM) is not None
    del_test_entry()


def test_add_dup_term(temp_entry):
    with pytest.raises(ValueError):
        qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)


def test_delete(new_entry):
    qry.delete(TEST_TERM, qry.TEST_GOOD_PHRASE)
    assert qry.get_by_term(TEST_TERM) is None
