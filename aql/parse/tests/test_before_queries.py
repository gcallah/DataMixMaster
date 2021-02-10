# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Tests before_queries.py.
"""
import pytest

from aql.constants import BEFORE_QUERIES
from aql.obj.base import AQLDict, AQLObject
from aql.parse.before_queries import parse_before_queries
from exceptions.exceptions import BadQueryError


def test_full():
    """
    Test that we can parse a before-queries section that has all the fields we
    support.
    """
    section = dict(freq='7D', origin='2020-02-01')
    res = parse_before_queries(section)
    assert res == AQLDict(
        BEFORE_QUERIES,
        dict(freq=AQLObject('7D'),
             origin=AQLObject('2020-02-01'))
    )


def test_unknown_field():
    """
    Test that we raise an error if section has key we don't support.
    """
    section = dict(freq='7D', origin='2020-02-01', unknown='whoops')
    with pytest.raises(BadQueryError):
        parse_before_queries(section)
