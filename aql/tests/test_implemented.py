
"""
Tests for implemented module of AQL.
"""

from aql.aql_entities import AQLProg
import aql.implemented as impl


def test_bad_type():
    assert impl.implemented("String won't work!") is False
    assert impl.implemented(35) is False
    assert impl.implemented({}) is False


def test_good_input():
    prog = AQLProg("Empty program!", {}, [])
    assert impl.implemented(prog) is True
