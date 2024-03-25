"""
Tests for the security manager.
"""
import security.security_manager as sm

TEST_PROTOCOL = 'Test-Protocol'


def test_get_manager():
   assert sm.get_manager('Not a security protocol!') is None 
