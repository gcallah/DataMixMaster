import pytest
import data.auth as auth


def test_good_phrase():
    assert auth.phrase_ok(auth.TEST_RESOURCE, auth.TEST_GOOD_PHRASE)


def test_bad_phrase():
    """
    The nonsense used here is an extremely unlikely passphrase.
    """
    assert not auth.phrase_ok(auth.TEST_RESOURCE, '734t375ewyufgfggef')
