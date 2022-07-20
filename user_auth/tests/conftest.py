import pytest
import user_auth.models as mdls
import user_auth.tests.helpers as thlp

from sqlalchemy.orm import Session
from user_auth.db import engine
from user_auth.models import Base, User
from user_auth.signup import signup


@pytest.fixture(scope='module')
def connection():
    conn = engine.connect()
    yield conn
    conn.close()


@pytest.fixture(scope="session")
def tables():
    """
    Instantiates all DB tables.
    """
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture(scope='function')
def user():
    email = thlp.gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    return User.get(email)


@pytest.fixture(scope='function')
def session(connection, tables):
    """
    This fixture creates a session for interacting with the user db.

    It will create a DB connection and initialize DB tables (if necessary).

    After being used for a test, it closes the session.
    """
    # todo: find a way to rollback db changes every test
    session = Session(bind=connection)
    yield session
    session.close()
