"""
Test helpers.
"""
import random
import string

TEST_PW = 'password'


def gen_email():
    """
    Generates a random email string.
    """
    uname = ''.join([random.choice(string.ascii_letters) for i in range(6)])
    return f'{uname}@somedomain.com'.lower()
