import pytest

import glossary.query as qry

TEST_ACRONYM = 'A'
TEST_TERM = 'Acronym'

TEST_ENTRY = {
    qry.ACRONYM: TEST_ACRONYM,
    qry.DEFINITION: 'An acronym is a new term made from 1st letters.',
    qry.TERM: TEST_TERM,
}


@pytest.fixture(scope='function')
def temp_entry():
    """
    Creates a entry, then deletes it after test runs.
    """
    qry.add(TEST_ENTRY, qry.TEST_GOOD_PHRASE)
    yield
    qry.delete(TEST_TERM, qry.TEST_GOOD_PHRASE)


def test_is_valid():
    assert qry.is_valid(qry.TEST_GOOD_PHRASE)


def test_is_not_valid():
    assert not qry.is_valid('Not the right phrase!')


def test_fetch_list(temp_entry):
    gloss = qry.fetch_list()
    assert isinstance(gloss, list)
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
