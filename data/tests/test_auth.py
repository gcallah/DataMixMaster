import pytest
import data.auth as auth


@pytest.fixture(scope='function')
def temp_key():
    pass


def test_is_valid_key():
    assert auth.is_valid_auth_key(auth.TEST_GOOD_PHRASE)


def test_is_not_valid_key_too_short():
    assert not auth.is_valid_auth_key('2short')


def test_is_not_valid_key_bad_type():
    assert not auth.is_valid_auth_key(17)


def test_is_valid_feature():
    assert auth.is_valid_feature(auth.ADD_DATASET)


def test_is_not_valid_feature():
    assert not auth.is_valid_feature('Surely not a feature!')


def test_good_phrase():
    assert auth.phrase_ok(auth.ADD_DATASET, auth.TEST_GOOD_PHRASE)


def test_bad_phrase():
    """
    The nonsense used here is an extremely unlikely passphrase.
    """
    assert not auth.phrase_ok(auth.ADD_DATASET, '734t375ewyufgfggef')


def test_add_auth_key():
    assert auth.add_auth_key(auth.TEST_GOOD_PHRASE, 'gcallah@mac.com') is not None


def test_add_bad_auth_key():
    assert auth.add_auth_key('2short', 'gcallah@mac.com') is None
