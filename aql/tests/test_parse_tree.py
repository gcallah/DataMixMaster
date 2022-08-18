import pytest

import aql.parse_tree as ptr
import aql.aql_prog as aqlp


@pytest.fixture(scope='function')
def new_tree():
    return ptr.create_tree()


def test_create_tree():
    assert isinstance(ptr.create_tree(), aqlp.AQLProg)


def test_add_comp(new_tree):
    assert ptr.add_comp(new_tree, ptr.SAMPLE_NAME, 'value') == ptr.ADDED


def test_bad_add_comp(new_tree):
    assert ptr.add_comp(new_tree, 'Bad name', 0) == ptr.NOT_ADDED


def test_tree_contains(new_tree):
    ptr.add_comp(new_tree, ptr.SAMPLE_NAME, 'value')
    assert new_tree.contains(ptr.SAMPLE_NAME)


def test_tree_does_not_contain(new_tree):
    assert not new_tree.contains('Not a component name!')
