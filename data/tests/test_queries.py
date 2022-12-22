import pytest

import data.queries as qrys


TEST_QUERY = {'api_ids': '200', 'fmt': 'json', 'freq': '1Y'}


@pytest.fixture(scope='function')
def query():
    """
    Creates an active API for the tests. Deletes it after the test is finished.
    This code also exist in the APIs test module, but we duplicate it here to
    avoid creating a dependency between test modules!
    """
    _id = qrys.add_query(TEST_QUERY)
    yield
    qrys.del_query(_id)


def test_fetch_queries(query):
    assert len(qrys.fetch_queries()) >= 1


def test_add_query():
    _id = qrys.add_query(TEST_QUERY)
    assert _id is not None
    qrys.del_query(_id)


def test_del_query():
    _id = qrys.add_query(TEST_QUERY)
    qrys.del_query(_id)
    assert qrys.fetch_query(_id) is None
