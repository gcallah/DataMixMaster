"""
Tests for the security manager.
"""
import json
import pytest

import security.sec_manager as sm

TEST_PROTOCOL_NM = 'Test-Protocol'
TEST_PROTOCOL = sm.SecProtocol(TEST_PROTOCOL_NM)

GOOD_AUTH_KEY = True
GOOD_PASS_PHRASE = 'A pass phrase'
GOOD_IP_ADDRESS = '127.0.0.1'
GOOD_VALID_USERS = ['gene@mac.com', 'kris@smack.com']
TEST_NAME = 'test name'

GOOD_SEC_CHECKS = sm.SecChecks(auth_key=GOOD_AUTH_KEY,
                               pass_phrase=GOOD_PASS_PHRASE,
                               ip_address=GOOD_IP_ADDRESS,
                               valid_users=GOOD_VALID_USERS,)

GOOD_PROTOCOL = sm.SecProtocol(TEST_NAME,
                               create=GOOD_SEC_CHECKS,
                               read=GOOD_SEC_CHECKS,
                               update=GOOD_SEC_CHECKS,
                               delete=GOOD_SEC_CHECKS)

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


def test_delete(new_protocol):
    sm.delete(TEST_PROTOCOL_NM)
    assert sm.fetch_by_key(TEST_PROTOCOL_NM) is None


def test_delete_missing():
    with pytest.raises(ValueError):
        sm.delete('Will not find this protocol!')
