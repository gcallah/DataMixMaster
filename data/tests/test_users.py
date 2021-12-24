"""
This module tests our code for managing users.
"""

import os
import data.users as usr

KNOWN_TEST_USER = 'test999@koukoudata.com'
GARBAGE_TEST_USER = 'suhdfhjgfh'  # not even valid email addr!
TRAVIS = os.environ.get('TRAVIS', False)


def test_user_exists():
    if not TRAVIS:
        assert(usr.user_exists(KNOWN_TEST_USER))
        assert(usr.user_exists(GARBAGE_TEST_USER) == False)


def test_create_user():
    if not TRAVIS:
        assert(usr.create_user(KNOWN_TEST_USER, 'Floooby!')
               == usr.EMAIL_EXISTS)
