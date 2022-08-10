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
