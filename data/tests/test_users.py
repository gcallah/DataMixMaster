"""
This module tests our code for managing users.
"""

import os
import random

import data.users as usr

KNOWN_TEST_USER = 'test999@koukoudata.com'
GARBAGE_TEST_USER = 'suhdfhjgfh'  # not even valid email addr!
USE_MONGO = os.environ.get('USE_MONGO', False)
GIANT_INT = 10 ** 20
EMAIL_SUFFIX = '@someplace.com'
VALID_PASSWD = 'Fl000by!'
CRAP_PASSWD = ''  # should never be allowed!


def gen_new_user_email():
    """
    We will generate a valid, random email address.
    """
    return ('user' + str(random.randint(0, GIANT_INT))
            + EMAIL_SUFFIX)


def test_get_user_key():
    if not USE_MONGO:
        new_email = gen_new_user_email()
        assert(usr.get_user_key(new_email, VALID_PASSWD) is None)
        # usr.create_user(new_email, VALID_PASSWD)


def test_are_creds_ok():
    if not USE_MONGO:
        new_email = gen_new_user_email()
        assert(usr.are_creds_ok(new_email, VALID_PASSWD) == False)
        usr.create_user(new_email, VALID_PASSWD)
        assert(usr.are_creds_ok(new_email, VALID_PASSWD))
        assert(usr.are_creds_ok(new_email, CRAP_PASSWD) == False)


def test_user_exists():
    if not USE_MONGO:
        usr.create_user(KNOWN_TEST_USER, VALID_PASSWD)
        assert(usr.user_exists(KNOWN_TEST_USER))
        assert(usr.user_exists(GARBAGE_TEST_USER) == False)
        usr.del_user(KNOWN_TEST_USER, VALID_PASSWD)


def test_create_user():
    if not USE_MONGO:
        usr.create_user(KNOWN_TEST_USER, VALID_PASSWD)
        assert(usr.create_user(KNOWN_TEST_USER, VALID_PASSWD)
               == usr.EMAIL_EXISTS)
        assert(usr.create_user(gen_new_user_email(),
                               VALID_PASSWD)
                               == usr.SUCCESS)
        usr.del_user(KNOWN_TEST_USER, VALID_PASSWD)
