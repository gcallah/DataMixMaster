
"""
Test module for query.py.
"""
import pytest

import query.query as qry

TEST_SRC_IDS = ['asc', 'dfg']
TEST_BAD_SRC_IDS = [46.8, 'dfg']
TEST_NM = 'Test name'


def test_init():
    query = qry.Query(TEST_NM, src_ids=TEST_SRC_IDS)
    assert isinstance(query, qry.Query)
    assert query.get_name() == TEST_NM
    assert len(query) == len(TEST_SRC_IDS)

def test_bad_init():
    with pytest.raises(ValueError):
        query = qry.Query(TEST_NM, src_ids=TEST_BAD_SRC_IDS)

def test_add_src_id():
    query = qry.Query(TEST_NM, src_ids=TEST_SRC_IDS)
    prev = len(query)
    query.add_src_id('new_id')
    assert len(query) == prev + 1
