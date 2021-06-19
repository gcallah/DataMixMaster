from http.client import OK

from user_auth import PASSWORD, EMAIL, FIRST_NAME, LAST_NAME, AUTH_KEY
from user_auth.tests.helpers import gen_email


def test_signup(client, tables):
    resp = client.post('/signup', json={
        EMAIL: gen_email(),
        PASSWORD: 'pw',
        FIRST_NAME: 'fn',
        LAST_NAME: 'ln'
    })
    assert resp.status_code == OK
    assert AUTH_KEY in resp.json
    assert isinstance(resp.json[AUTH_KEY], str)