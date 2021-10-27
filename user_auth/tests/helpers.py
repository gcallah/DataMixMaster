"""
Test helpers.
"""
import random
import string

TEST_PW = 'password'
RAND_STR_LENGTH = 6


def gen_email():
    """
    Generates a random email string.
    """
    uname = _gen_rand_str()
    return f'{uname}@somedomain.com'.lower()


def gen_tier_abbr():
    return _gen_rand_str()


def gen_pay_prov_sid():
    return _gen_rand_str()


def _gen_rand_str():
    return ''.join([random.choice(string.ascii_letters) for i in range(RAND_STR_LENGTH)])
