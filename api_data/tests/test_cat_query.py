"""
This module tests our code for managing API categories.
"""
import pytest

import api_data.cat_query as cqry

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'
GARBAGE_CAT = 'Cat code that will never be used.'
FACT1 = 'fact1'
FACT2 = 'fact2'
TEST_FACTS = [FACT1, FACT2]
TEST_CAT_REC = {
    cqry.CAT_CODE: TEST_CAT_CODE,
    cqry.CAT_NM: TEST_CAT_NM,
    cqry.FACTORS: TEST_FACTS,
}


def del_test_cat():
    try:
        # Just in case it was leftover:
        cqry.delete(TEST_CAT_CODE)
    except Exception:
        pass


@pytest.fixture(scope='function')
def temp_cat():
    """
    Category fixture. Creates a category, then deletes it after test runs.
    """
    print(f'{globals().get("cat_collect")=}')
    del_test_cat()
    cqry.add(TEST_CAT_CODE, TEST_CAT_NM, TEST_FACTS)
    yield
    cqry.delete(TEST_CAT_CODE)


@pytest.fixture(scope='function')
def new_cat():
    """
    Category fixture. Creates a category, but does NOT delete it.
    """
    del_test_cat()
    cqry.add(TEST_CAT_CODE, TEST_CAT_NM, TEST_FACTS)


def test_fetch_list(temp_cat):
    categories = cqry.fetch_list()
    assert(isinstance(categories, list))
    assert(len(categories) > 0)


def test_fetch_dict(temp_cat):
    categories = cqry.fetch_dict()
    assert(isinstance(categories, dict))
    assert(len(categories) > 0)
    for cat_code in categories:
        assert isinstance(categories[cat_code], dict)


def test_fetch_by_code(temp_cat):
    assert cqry.fetch_by_code(TEST_CAT_CODE) == TEST_CAT_REC


def test_delete(new_cat):
    assert cqry.delete(TEST_CAT_CODE) is not None


def test_delete_doesnt_exist():
    with pytest.raises(ValueError):
        cqry.delete(GARBAGE_CAT)


def test_create_dup_cat(temp_cat):
    with pytest.raises(ValueError):
        cqry.add(TEST_CAT_CODE, TEST_CAT_NM, TEST_FACTS)


def test_exists(temp_cat):
    """
    Test whether we can tell that a category exists or not.
    """
    assert cqry.exists(TEST_CAT_CODE)
    assert not cqry.exists(GARBAGE_CAT)


def test_get_choices_by_fact(temp_cat):
    choices = cqry.get_choices_by_fact()
    assert FACT1 in choices
    assert FACT2 in choices


def test_get_choices(temp_cat):
    choices = cqry.get_choices()
    assert TEST_CAT_CODE in choices
