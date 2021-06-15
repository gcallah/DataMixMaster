import random
import string

from sqlalchemy import text, select
from sqlalchemy.orm import Session

from user_auth.db import engine
from user_auth.models import User


def test_connection():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 'hello world'"))
        assert result.all() == [('hello world',)]


def test_insert_and_select():
    """
    Test inserting a row into the User table and selecting it.
    """
    email = gen_email()
    new_user = User(email=email, first_name="g", last_name="c")
    with Session(engine) as session:
        session.add(new_user)
        session.flush()
        session.commit()

    with Session(engine) as session:
        stmt = select(User).where(User.email == email)
        res = session.execute(stmt).all()
        assert len(res[0]) == 1
        assert res[0].User.email == email


def gen_email():
    uname = ''.join([random.choice(string.ascii_letters) for i in range(6)])
    return f'{uname}@somedomain.com'
