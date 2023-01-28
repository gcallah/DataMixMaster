"""
This module tests our code for managing users.
"""

import os
import random

import pytest

import data.db_connect as dbc
import data.users as usr

TEST_EMAIL = 'test1729@koukoudata.com'
# KNOWN_TEST_USER is for tests not using a fixture:
# should be gradually eliminated.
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


@pytest.fixture(scope='function')
def a_user():
    usr.create_user(TEST_EMAIL, TEST_FN, TEST_LN, VALID_PASSWD, TEST_SALT)
    yield
    usr.del_user(TEST_EMAIL)


def test_list_users():
    users = usr.list_users()
    assert isinstance(users, list)
    assert len(users) > 0


def test_get_user_key(a_user):
    key = usr.get_user_key(TEST_EMAIL)
    assert key is not None
    assert isinstance(key, str)


def test_get_bad_user_key():
    key = usr.get_user_key(GARBAGE_TEST_USER)
    assert key is None


def test_user_exists(a_user):
    assert usr.user_exists(TEST_EMAIL)


def test_user_not_exists(a_user):
    assert not usr.user_exists(GARBAGE_TEST_USER)


def test_create_user():
    ret = usr.create_user(KNOWN_TEST_USER, TEST_FN,
                          TEST_LN, VALID_PASSWD,
                          TEST_SALT, TEST_ORG)
    assert ret is not None
    usr.del_user(KNOWN_TEST_USER)


def test_replace_rpt_recips():
    usr.create_user(KNOWN_TEST_USER, TEST_FN, TEST_LN, VALID_PASSWD,
                    TEST_SALT, TEST_ORG)
    new_recips = ['fred@mac.com', 'bean@gmail.com']
    ret = usr.replace_rpt_recips(KNOWN_TEST_USER, new_recips)
    user = usr.fetch_user(KNOWN_TEST_USER)
    assert user[usr.RPT_RECIPS] == new_recips
    usr.del_user(KNOWN_TEST_USER)


def test_add_rpt_recip():
    usr.create_user(KNOWN_TEST_USER, TEST_FN, TEST_LN, VALID_PASSWD,
                    TEST_SALT, TEST_ORG)
    recips = usr.add_rpt_recip(KNOWN_TEST_USER, 'fred@mac.com')
    assert 'fred@mac.com' in recips
    usr.del_user(KNOWN_TEST_USER)


def test_add_rpt_recip_bad_user():
    recips = usr.add_rpt_recip(GARBAGE_TEST_USER, 'fred@mac.com')
    assert recips is None


def test_add_rpt_recip_bad_recip():
    with pytest.raises(TypeError):
        recips = usr.add_rpt_recip(KNOWN_TEST_USER, 7)


def test_get_rpt_recips():
    usr.create_user(KNOWN_TEST_USER, TEST_FN, TEST_LN, VALID_PASSWD,
                    TEST_SALT, TEST_ORG)
    recips = usr.get_rpt_recips(KNOWN_TEST_USER)
    assert isinstance(recips, list)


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
    assert user[usr.PAY_PROV_USER_ID] == TEST_PAY_PROV_USER_ID
    usr.del_user(usr.TEST_EMAIL)
