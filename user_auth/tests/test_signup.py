"""
Tests user_auth/signup.py
"""
import pytest

from exceptions.exceptions import UserAlreadyExists
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email
import data.users as usr


def test_signup_happy_path(tables):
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
    assert User.get(email)
    assert usr.fetch_user(email)

def test_signup_initial_login():
    # TODO: Test that the initial signup also logs the user in.
    pass


def test_singup_already_exists(session):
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
    with pytest.raises(UserAlreadyExists):
        signup(
            email=email,
            pw='someotherpw',
            fname='s',
            lname='c',
        )
