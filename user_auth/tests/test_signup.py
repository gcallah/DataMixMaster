"""
Tests user_auth/signup.py
"""
import pytest

from exceptions.exceptions import UserAlreadyExists
from user_auth.models import User
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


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
    user = User.get(email)
    assert user.num_logins == 1


def test_singup_already_exists(session):
    """
    Tests that we raise an error if the client tries to signup a user
    who already exists.
    """
    email = gen_email()
    User(
        email=email,
        first_name='s',
        last_name='c',
        password='pw',
        salt='salt',
    ).save()
    with pytest.raises(UserAlreadyExists):
        signup(
            email=email,
            pw='someotherpw',
            fname='s',
            lname='c',
        )
