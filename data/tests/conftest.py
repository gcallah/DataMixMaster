import pytest

import data.cats as ct
import data.db_connect as dbc

TEST_CAT_CODE = 'test_cat'
TEST_CAT_NM = 'Test Cat'


@pytest.fixture(scope='function')
def cat():
    """
    Session fixture. Rolls back all DB changes - even committed ones.
    """
    if dbc.USE_MONGO:
        ct.create_cat(TEST_CAT_CODE, TEST_CAT_NM)
