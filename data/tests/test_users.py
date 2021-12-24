"""
This module tests our code for managing users.
"""

import os
import random

import data.users as usr

KNOWN_TEST_USER = 'test999@koukoudata.com'
GARBAGE_TEST_USER = 'suhdfhjgfh'  # not even valid email addr!
TRAVIS = os.environ.get('TRAVIS', False)
GIANT_INT = 10 ** 20
EMAIL_SUFFIX = '@someplace.com'
VALID_PASSWD = 'Fl000by!'


def gen_new_user_email():
    """
    We will generate a valid, random email address.
    """
    return ('user' + str(random.randint(0, GIANT_INT))
            + EMAIL_SUFFIX)


def test_is_passwd_ok():
    if not TRAVIS:
        new_email = gen_new_user_email()
        usr.create_user(new_email, VALID_PASSWD)
        assert(usr.is_passwd_ok(new_email, VALID_PASSWD))


def test_user_exists():
    if not TRAVIS:
        assert(usr.user_exists(KNOWN_TEST_USER))
        assert(usr.user_exists(GARBAGE_TEST_USER) == False)


def test_create_user():
    if not TRAVIS:
        assert(usr.create_user(KNOWN_TEST_USER, VALID_PASSWD)
               == usr.EMAIL_EXISTS)
        assert(usr.create_user(gen_new_user_email(),
                               VALID_PASSWD)
                               == usr.SUCCESS)
