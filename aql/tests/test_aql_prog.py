import pytest

import aql.aql_prog as aqlp

TEST_NAME = 'AQL test object'
TEST_DICT = {TEST_NAME: aqlp.AQLObject(TEST_NAME)}
TEST_ORDER = [TEST_NAME]
# Every instance of AQLProg gets a JOIN component.
TEST_PROG_ORDER = [aqlp.JOIN, TEST_NAME]


def test_aql_prog_init():
    assert isinstance(aqlp.AQLProg(TEST_NAME, TEST_DICT, TEST_PROG_ORDER),
                      aqlp.AQLProg)


def test_aql_prog_init_bad_order():
    """
    TEST_ORDER will be missing JOIN.
    """
    with pytest.raises(ValueError):
        aqlp.AQLProg(TEST_NAME, TEST_DICT, TEST_ORDER)


def test_aql_prog_exec():
    ap = aqlp.AQLProg(TEST_NAME, {}, TEST_PROG_ORDER)
    assert isinstance(ap.exec(), aqlp.DataSet)
