"""
Tests user_data/signup.py
"""
import pytest

import backendcore.users.query as usr

from user_data.signup import signup

from security.tests.helpers import gen_email


def test_signup():
    """
    Tests that we can successfully signup a user if valid information is
    given.
    """
    email = gen_email()
    signup(
        email=email,
        pw='pw',
        fname='g',
        lname='c'
    )
    assert usr.fetch_user(email)


def test_signup_already_exists():
    """
    Tests that we raise an error if the client tries to signup a user
    who already exists.
    """
    email = gen_email()
    signup(
        email=email,
        pw='someotherpw',
        fname='s',
        lname='c',
    )
    with pytest.raises(ValueError):
        signup(
            email=email,
            pw='someotherpw',
            fname='s',
            lname='c',
        )
