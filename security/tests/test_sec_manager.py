"""
Tests for the security manager.
"""
import json
import pytest
from unittest.mock import patch

import backendcore.users.query as usr

# Importing from tests is strictly forbidden!
# from backendcore.users.tests.test_query import (A_USERS_EMAIL, user_login)

import security.auth_key as akey
import security.sec_manager as sm

TEST_PROTOCOL_NM = 'Test-Protocol'
TEST_PROTOCOL = sm.SecProtocol(TEST_PROTOCOL_NM)

GOOD_AUTH_KEY = sm.GOOD_AUTH_KEY
GOOD_PASS_PHRASE = sm.GOOD_PASS_PHRASE
GOOD_IP_ADDRESS = sm.GOOD_IP_ADDRESS
GOOD_VALID_USERS = sm.GOOD_VALID_USERS
TEST_NAME = sm.TEST_NAME

GOOD_SEC_CHECKS = sm.GOOD_SEC_CHECKS
GOOD_PROTOCOL = sm.GOOD_PROTOCOL

NOT_A_STR = 17  # could be any non-str value!


def test_init_sec_checks_w_defaults():
    assert isinstance(sm.SecChecks(), sm.SecChecks)


def test_init_sec_checks_w_vals():
    assert isinstance(sm.SecChecks(
                          auth_key=GOOD_AUTH_KEY,
                          pass_phrase=GOOD_PASS_PHRASE,
                          ip_address=GOOD_IP_ADDRESS,
                          valid_users=GOOD_VALID_USERS,
                      ),
                      sm.SecChecks)


def test_init_sec_checks_bad_auth_key():
    with pytest.raises(TypeError):
        sm.SecChecks(auth_key='Not a boolean!')


def test_init_sec_checks_bad_users():
    with pytest.raises(TypeError):
        sm.SecChecks(valid_users='Not a list!')


def test_init_sec_checks_a_bad_user():
    with pytest.raises(TypeError):
        sm.SecChecks(valid_users=['A list but...', NOT_A_STR])


def test_init_sec_checks_bad_ip_address():
    with pytest.raises(TypeError):
        sm.SecChecks(ip_address=['list', 'not', 'good', 'here'])


def test_init_sec_checks_bad_pass_phrase():
    with pytest.raises(TypeError):
        sm.SecChecks(pass_phrase=['list', 'not', 'good', 'here'])


def test_sec_checks_to_json():
    json_obj = GOOD_SEC_CHECKS.to_json()
    assert json_obj is not None
    json_str = json.dumps(json_obj)
    assert(isinstance(json_str, str))


def test_sec_checks_str():
    assert(isinstance(str(GOOD_SEC_CHECKS), str))


def test_is_sec_checks_valid_user():
    assert GOOD_SEC_CHECKS.is_valid_user(sm.TEST_EMAIL)


def test_is_sec_checks_not_valid_user():
    assert not GOOD_SEC_CHECKS.is_valid_user('Not a user on the list!')


def test_is_sec_checks_valid_user_by_default():
    assert sm.NO_USERS_SEC_CHECKS.is_valid_user('Any user should be valid!')


def test_init_protocol_w_defaults():
    assert isinstance(sm.SecProtocol(TEST_NAME), sm.SecProtocol)


def test_init_protocol_w_good_vals():
    assert isinstance(sm.SecProtocol(
                          TEST_NAME,
                          create=GOOD_SEC_CHECKS,
                          read=GOOD_SEC_CHECKS,
                          update=GOOD_SEC_CHECKS,
                          delete=GOOD_SEC_CHECKS
                      ),
                      sm.SecProtocol)


def test_init_protocol_w_bad_name():
    with pytest.raises(TypeError):
        sm.SecProtocol(NOT_A_STR)


def test_init_protocol_w_bad_create():
    with pytest.raises(TypeError):
        sm.SecProtocol('a name', create='Not a sec check obj')


def test_init_protocol_w_bad_read():
    with pytest.raises(TypeError):
        sm.SecProtocol('a name', read='Not a sec check obj')


def test_init_protocol_w_bad_update():
    with pytest.raises(TypeError):
        sm.SecProtocol('a name', update='Not a sec check obj')


def test_init_protocol_w_bad_delete():
    with pytest.raises(TypeError):
        sm.SecProtocol('a name', delete='Not a sec check obj')


def test_protocol_str():
    assert(isinstance(str(GOOD_PROTOCOL), str))


def test_protocol_to_json():
    json_obj = GOOD_PROTOCOL.to_json()
    assert json_obj is not None
    json_str = json.dumps(json_obj)
    assert(isinstance(json_str, str))


@patch('security.auth_key.is_valid_key', autospec=True, return_value=True)
def test_protocol_is_valid_user(mock_is_valid_key):
    assert GOOD_PROTOCOL.is_valid_user(sm.CREATE, sm.TEST_EMAIL, 'valid key')


@patch('security.auth_key.is_valid_key', autospec=True, return_value=False)
def test_protocol_is_not_valid_user(mock_is_valid_key):
    assert not GOOD_PROTOCOL.is_valid_user(sm.CREATE, 'Not a valid user!',
                                           'doesn\'t matter')


@patch('security.auth_key.is_valid_key', autospec=True, return_value=True)
def test_protocol_is_valid_user_no_action(mock_is_valid_key):
    # All users have access to unknown actions.
    assert GOOD_PROTOCOL.is_valid_user('Not an action!', 'User don\'t matter')


def add_protocol():
    sm.add(TEST_PROTOCOL)


@pytest.fixture(scope='function')
def temp_protocol():
    add_protocol()
    yield
    sm.delete(TEST_PROTOCOL_NM)


# This one is not self-deleting.
@pytest.fixture(scope='function')
def new_protocol():
    add_protocol()


def test_fetch_by_key_missing_protocol():
   assert sm.fetch_by_key('Not a security protocol!') is None


def test_fetch_by_key_protocol(temp_protocol):
   assert sm.fetch_by_key(TEST_PROTOCOL_NM) is not None


def test_add():
    sm.add(TEST_PROTOCOL)
    sm.delete(TEST_PROTOCOL_NM)


def test_add_duplicate(temp_protocol):
    with pytest.raises(ValueError):
        sm.add(TEST_PROTOCOL)


def test_add_not_protocol():
    with pytest.raises(TypeError):
        sm.add("This is not a protocol")


def test_delete(new_protocol):
    sm.delete(TEST_PROTOCOL_NM)
    assert sm.fetch_by_key(TEST_PROTOCOL_NM) is None


def test_delete_missing():
    with pytest.raises(ValueError):
        sm.delete('Will not find this protocol!')


@pytest.mark.skip("Tests are not allowed to import from tests.")
def test_is_valid_user(user_login, temp_protocol):
    auth_key = akey.get_user_key(A_USERS_EMAIL)
    assert sm.is_valid_user(TEST_PROTOCOL_NM, sm.CREATE, A_USERS_EMAIL,
                            auth_key)


@pytest.mark.skip("Tests are not allowed to import from tests.")
def test_is_valid_user_missing_protocol(user_login, temp_protocol):
    # by default, all users are valid
    auth_key = akey.get_user_key(A_USERS_EMAIL)
    assert sm.is_valid_user('No such protocol', sm.CREATE, A_USERS_EMAIL,
                            auth_key)


@pytest.mark.skip("Tests are not allowed to import from tests.")
def test_is_valid_user_missing_action(user_login, temp_protocol):
    # by default, all users are valid
    auth_key = akey.get_user_key(A_USERS_EMAIL)
    assert sm.is_valid_user(TEST_PROTOCOL_NM, 'No such action!', A_USERS_EMAIL,
                            auth_key)


@pytest.mark.skip("Tests are not allowed to import from tests.")
def test_is_not_valid_user(user_login, temp_protocol):
    auth_key = akey.get_user_key(A_USERS_EMAIL)
    ret = sm.is_valid_user(TEST_PROTOCOL_NM, sm.CREATE, 'Not a valid user!',
                            auth_key)
    assert ret is False


@pytest.mark.skip("Tests are not allowed to import from tests.")
def test_is_valid_auth_key(user_login, temp_protocol):
    auth_key = akey.get_user_key(A_USERS_EMAIL)
    assert sm.is_valid_auth_key(TEST_PROTOCOL_NM, sm.CREATE, auth_key)


def test_is_valid_auth_key_invalid(temp_protocol):
    assert not sm.is_valid_auth_key(TEST_PROTOCOL_NM, sm.CREATE, 'fake auth_key')
