"""
This module tests our code for managing users.
"""

import data.users as usr

KNOWN_TEST_USER = 'test999@koukoudata.com'
GARBAGE_TEST_USER = 'suhdfhjgfh'  # not even valid email addr!


def test_user_exists():
    assert(usr.user_exists(KNOWN_TEST_USER))
    assert(usr.user_exists(GARBAGE_TEST_USER) == False)


def test_create_user():
    assert(usr.create_user(KNOWN_TEST_USER, 'Floooby!')
           == usr.EMAIL_EXISTS)
