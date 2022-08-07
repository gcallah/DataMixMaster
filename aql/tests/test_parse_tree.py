import pytest

import aql.parse_tree as ptr
import aql.aql_prog as aqlp


def test_create_tree():
    assert isinstance(ptr.create_tree(), aqlp.AQLProg)

