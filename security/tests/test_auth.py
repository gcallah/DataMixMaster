import pytest
import security.auth as auth

TEST_GOOD_KEY = 'This should be a fine key 2day!'
TEST_BAD_KEY = '2short'

TEST_GOOD_USER = 'gcallah@mac.com'


@pytest.fixture(scope='function')
def temp_key():
    _id = auth.add_auth_key(TEST_GOOD_KEY, 'gcallah@mac.com')
    yield
    auth.del_auth_key_by_id(_id)


def test_fetch_by_auth_key(temp_key):
    assert auth.fetch_by_auth_key(TEST_GOOD_KEY, TEST_GOOD_USER) is not None


def test_fetch_by_bad_auth_key(temp_key):
    assert auth.fetch_by_auth_key(TEST_BAD_KEY, TEST_GOOD_USER) is None


def test_is_valid_auth_key():
    assert auth.is_valid_auth_key(TEST_GOOD_KEY)


def test_is_not_valid_auth_key_too_short():
    assert not auth.is_valid_auth_key(TEST_BAD_KEY)


def test_is_not_valid_auth_key_bad_type():
    assert not auth.is_valid_auth_key(17)


def test_is_valid_feature():
    assert auth.is_valid_feature(auth.ADD_DATASET)


def test_is_not_valid_feature():
    assert not auth.is_valid_feature('Surely not a feature!')


def test_good_phrase(temp_key):
    assert auth.phrase_ok(auth.ADD_DATASET, TEST_GOOD_KEY, TEST_GOOD_USER)


def test_bad_phrase():
    assert not auth.phrase_ok(auth.ADD_DATASET, TEST_BAD_KEY, TEST_GOOD_USER)


def test_add_auth_key():
    assert auth.add_auth_key(TEST_GOOD_KEY, TEST_GOOD_USER) is not None


def test_add_bad_auth_key():
    assert auth.add_auth_key(TEST_BAD_KEY, TEST_GOOD_USER) is None
