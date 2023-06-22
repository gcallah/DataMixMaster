import pytest
import user_auth.tests.helpers as thlp

from user_auth.signup import signup
import user_data.users as usr


@pytest.fixture(scope='function')
def user():
    email = thlp.gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    return usr.fetch_user(email)
