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
def session(connection, tables):
    """
    Session fixture. Rolls back all DB changes - even committed ones.
    """
    # todo: find a way to rollback db changes every test
    session = Session(bind=connection)
    yield session
    session.close()


@pytest.fixture(scope='function')
def user():
    email = thlp.gen_email()
    signup(email=email, pw=thlp.TEST_PW, fname='first', lname='last')
    return User.get(email)


@pytest.fixture(scope='function')
def tier(session):
    # todo: do we really have to use the session fixture here?
    tier_abbr = thlp.gen_tier_abbr()
    tier = mdls.Tier(abbr=tier_abbr).save()
    price = mdls.Price().save()
    tier.price = price
    session.add(tier)
    session.commit()
    return tier
