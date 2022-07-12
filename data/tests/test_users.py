"""
This module tests our code for managing users.
"""

import os
import random

import data.db_connect as dbc
import data.users as usr

KNOWN_TEST_USER = 'test999@koukoudata.com'
GARBAGE_TEST_USER = 'suhdfhjgfh'  # not even valid email addr!
GIANT_INT = 10 ** 20
TEST_LN = "ln"
TEST_FN = "fn"
TEST_SALT = "fiaklsnfef"
TEST_ORG = "koukour inc"
EMAIL_SUFFIX = '@someplace.com'
VALID_PASSWD = 'Fl000by!'
CRAP_PASSWD = ''  # should never be allowed!


def gen_new_user_email():
    """
    We will generate a valid, random email address.
    """
    return ('user' + str(random.randint(0, GIANT_INT))
            + EMAIL_SUFFIX)


# def test_get_user_key():
#     new_email = gen_new_user_email()
#     assert(usr.get_user_key(new_email) is None)
#     # usr.create_user(new_email, VALID_PASSWD)


# def test_are_creds_ok():
#     new_email = gen_new_user_email()
#     assert(usr.are_creds_ok(new_email, VALID_PASSWD) == False)
#     usr.create_user(new_email, VALID_PASSWD)
#     assert(usr.are_creds_ok(new_email, VALID_PASSWD))
#     assert(usr.are_creds_ok(new_email, CRAP_PASSWD) == False)


def test_user_exists():
    usr.del_user(KNOWN_TEST_USER)
    usr.create_user(KNOWN_TEST_USER, TEST_FN,
                    TEST_LN, VALID_PASSWD,
                    TEST_SALT, TEST_ORG)
    assert(usr.user_exists(KNOWN_TEST_USER))
    assert(usr.user_exists(GARBAGE_TEST_USER) == False)
    usr.del_user(KNOWN_TEST_USER)


def test_create_user():
    ret = usr.create_user(KNOWN_TEST_USER, TEST_FN,
                          TEST_LN, VALID_PASSWD,
                          TEST_SALT, TEST_ORG)
    # assert(usr.create_user(KNOWN_TEST_USER, VALID_PASSWD)
    #        == usr.EMAIL_EXISTS)
    # assert(usr.create_user(gen_new_user_email(),
    #                        VALID_PASSWD)
    #                        == usr.SUCCESS)
    assert ret == usr.SUCCESS
    usr.del_user(KNOWN_TEST_USER)


TEST_PAY_PROV_USER_ID = 'test pay prov user id'


def test_update_pay_prov_sid():
    usr.create_test_user()
    usr.update_pay_prov_sid(usr.TEST_EMAIL, usr.TEST_PAY_PROV_SID)
    user = usr.fetch_user(usr.TEST_EMAIL)
    assert user[usr.PAY_PROV_SID] == usr.TEST_PAY_PROV_SID
    usr.del_user(usr.TEST_EMAIL)


def test_clear_pay_prov_sid():
    usr.create_test_user()
    usr.update_pay_prov_sid(usr.TEST_EMAIL, usr.TEST_PAY_PROV_SID)
    usr.clear_pay_prov_sid(usr.TEST_PAY_PROV_SID)
    user = usr.fetch_user(usr.TEST_EMAIL)
    assert user[usr.PAY_PROV_SID] == None
    usr.del_user(usr.TEST_EMAIL)


def test_update_user_pay_prov_id():
    usr.create_test_user_with_pay_prov_sid()
    usr.update_pay_prov_user_id(usr.TEST_PAY_PROV_SID, TEST_PAY_PROV_USER_ID)
    user = usr.fetch_user(usr.TEST_EMAIL)
    print(f'{user=}')
    assert user[usr.PAY_PROV_USER_ID] == TEST_PAY_PROV_USER_ID
    usr.del_user(usr.TEST_EMAIL)
