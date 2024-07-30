"""
Test helpers.
"""
import random
import string

import pytest

import backendcore.users.query as usr

from user_data.signup import signup

from security.sec_manager import TEST_EMAIL

TEST_PW = 'password'
RAND_STR_LENGTH = 6


def gen_email():
    """
    Generates a random email string.
    """
    uname = gen_rand_str().lower()
    return f'{uname}@koukoudata.com'


def gen_tier_abbr():
    return gen_rand_str()


def gen_pay_prov_sid():
    return gen_rand_str()


def gen_rand_str():
    return ''.join([random.choice(string.ascii_letters) for i in range(RAND_STR_LENGTH)])


def create_test_user():
    email = gen_email()
    signup(email=email, pw=TEST_PW, fname='first', lname='last')
    return usr.fetch_user(email)


@pytest.fixture(scope='function')
def temp_user():
    email = TEST_EMAIL
    signup(email=email, pw=TEST_PW, fname='first', lname='last')
    yield email
    usr.del_user(email)
