import pytest
import security.tests.helpers as thlp

import backendcore.users.query as usr

from user_data.signup import signup


@pytest.fixture(scope='function')
def user():
    email = thlp.gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    return usr.fetch_user(email)
