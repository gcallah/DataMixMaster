from http.client import OK, NOT_IMPLEMENTED

from user_auth import PASSWORD, EMAIL, FIRST_NAME, LAST_NAME, AUTH_KEY
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email


def test_signup(client, tables):
    """
    Test a signup request.
    """
    resp = client.post('/signup', json={
        EMAIL: gen_email(),
        PASSWORD: 'pw',
        FIRST_NAME: 'fn',
        LAST_NAME: 'ln'
    })
    assert resp.status_code == OK
    assert AUTH_KEY in resp.json
    assert isinstance(resp.json[AUTH_KEY], str)


def test_login(client, tables):
    """
    Test a login request.
    """
    email = gen_email()
    pw = 'pw'
    signup(email, pw, fname='fn', lname='ln')
    resp = client.post('/login', json={
        EMAIL: email,
        PASSWORD: pw
    })
    assert resp.status_code == OK
    assert AUTH_KEY in resp.json
    assert isinstance(resp.json[AUTH_KEY], str)


def test_valid_key(client, tables):
    """
    Test that we raise an error when we login a user with a invalid password.
    """
    resp = client.post('/valid_key', json={
        AUTH_KEY: 'some_auth_key'
    })
    assert resp.status_code == NOT_IMPLEMENTED
