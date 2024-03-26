"""
Tests for the security manager.
"""
import pytest
import security.sec_manager as sm

TEST_PROTOCOL_NM = 'Test-Protocol'
TEST_PROTOCOL = sm.SecProtocol(TEST_PROTOCOL_NM)


def add_protocol():
    sm.add(TEST_PROTOCOL_NM, TEST_PROTOCOL)


@pytest.fixture(scope='function')
def temp_protocol():
    add_protocol()
    yield
    sm.delete(TEST_PROTOCOL_NM)


# This one is not self-deleting.
@pytest.fixture(scope='function')
def new_protocol():
    add_protocol()


def test_get_missing_protocol():
   assert sm.get('Not a security protocol!') is None 


def test_get_protocol(temp_protocol):
   assert sm.get(TEST_PROTOCOL_NM) is not None


def test_add():
    sm.add(TEST_PROTOCOL_NM, TEST_PROTOCOL)
    sm.delete(TEST_PROTOCOL_NM)


def test_add_duplicate(temp_protocol):
    with pytest.raises(ValueError):
        sm.add(TEST_PROTOCOL_NM, TEST_PROTOCOL)


def test_delete(new_protocol):
    sm.delete(TEST_PROTOCOL_NM)
    assert sm.get(TEST_PROTOCOL_NM) is None


def test_delete_missing():
    with pytest.raises(ValueError):
        sm.delete('Will not find this protocol!')
