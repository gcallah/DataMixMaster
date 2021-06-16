import pytest

from sqlalchemy.orm import Session
from user_auth.db import engine
from user_auth.models import Base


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
    # todo: migrate away from this subtransaction pattern:
    # see the sqlalchemy docs:
    # https://docs.sqlalchemy.org/en/14/orm/session_transaction.html#migrating-from-the-subtransaction-pattern
    transaction = connection.begin()
    session = Session(bind=connection)
    yield session
    session.close()
    transaction.rollback()
