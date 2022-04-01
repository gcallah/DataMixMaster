from http.client import OK, UNAUTHORIZED

import pytest

from api_server.api_endpoints import app

from user_auth import (
    PASSWORD, EMAIL, FIRST_NAME, LAST_NAME, AUTH_KEY, ORG,
    USER_ID, PW_RESET_TOK, NEW_PW
)
from user_auth.signup import signup
from user_auth.login import login
from user_auth.tests.helpers import gen_email
from user_auth.password import create_pw_reset_token


@pytest.fixture
def client():
    """
    This fixture allows us to call our app's endpoints as a client.
    """
    return app.test_client()


def test_signup(client, tables):
    """
    This tests the signup function.
    A valid signup should return an auth key (a str).
    """
    email = gen_email()
    ret = signup(email, 'password', fname='fn', lname='ln')
    assert isinstance(ret, str)


def test_login(client, tables):
    """
    Test a login request.
    """
    email = gen_email()
    pw = 'pw'
    signup(email, pw, fname='fn', lname='ln')
    ret = login(email, pw)
    assert isinstance(ret, str)
