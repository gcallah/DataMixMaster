from http.client import OK, UNAUTHORIZED
from unittest.mock import patch

from user_auth import (
    PASSWORD, EMAIL, FIRST_NAME, LAST_NAME, AUTH_KEY, ORG,
    USER_ID, PW_RESET_TOK, NEW_PW
)
from user_auth.signup import signup
from user_auth.tests.helpers import gen_email
from user_auth.password import create_pw_reset_token


def test_signup(client, tables):
    """
    Test a signup request.
    """
    resp = client.post('/signup', json={
        EMAIL: gen_email(),
        PASSWORD: 'pw',
        FIRST_NAME: 'fn',
        LAST_NAME: 'ln',
        ORG: 'org'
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
    Test that the /valid_key endpoint accepts a valid key.
    """
    email = gen_email()
    pw = 'pw'
    key = signup(email, pw, fname='fn', lname='ln')
    resp = client.get('/valid_key', headers={
        AUTH_KEY: key
    })
    assert resp.status_code == OK


def test_req_pw_reset(client, tables, user):
    """
    Test the Request Password Reset endpoint.
    """
    # mock email call - we don't want to attempt to send an email
    # todo: code things so all email calls are mocked automatically
    #  - no need for special mock code
    with patch('emailer.send_pw_reset') as mock_send_pw_reset:
        resp = client.post('/pw_reset_token', json={
            EMAIL: user.email
        })
        assert mock_send_pw_reset.called
        assert resp.status_code == OK


def test_req_pw_reset_invalid_email(client, tables):
    """
    Test that if client requests pw reset for a non-existant user,
    we still respond with 200 OK. (We don't want malicious parties to
    discover what addresses are and are not in our system.)
    """
    # mock email call - we don't want to attempt to send an email
    # todo: code things so all email calls are mocked automatically
    #  - no need for special mock code
    with patch('emailer.send_pw_reset') as mock_send_pw_reset:
        resp = client.post('/pw_reset_token', json={
            EMAIL: "fake_email_addr@fakedomainnm.com"
        })
        assert not mock_send_pw_reset.called
        assert resp.status_code == OK


def test_reset_pw(client, tables, user):
    """
    Test password reset password.
    """
    tok, _ = create_pw_reset_token(user.email)
    resp = client.patch('/reset_pw', json={
        USER_ID: user.id,
        NEW_PW: 'new pw',
        PW_RESET_TOK: tok
    })
    assert resp.status_code == OK


def test_invalid_key(client, tables):
    """
    Test that the /valid_key endpoint returns an unauthorized response
    for a request that has an invalid authorization key.
    """
    resp = client.get('/valid_key', headers={
        AUTH_KEY: 'invalid key'
    })
    assert resp.status_code == UNAUTHORIZED


def test_no_key(client, tables):
    """
    Test that the /valid_key endpoint returns an unauthorized response
    for a request that has no authorization key.
    """
    resp = client.get('/valid_key')
    assert resp.status_code == UNAUTHORIZED
