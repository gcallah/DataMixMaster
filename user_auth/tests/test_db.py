import random
import string

from sqlalchemy import select

from user_auth.models import User


def test_insert_and_select(session):
    """
    Test inserting a row into the User table and selecting it.
    """
    email = gen_email()
    new_user = User(email=email,
                    first_name="g",
                    last_name="c",
                    password='pw',
                    salt='salt90891')
    session.add(new_user)
    session.commit()

    stmt = select(User)
    res = session.execute(stmt).all()
    assert len(res[0]) == 1
    assert res[0].User.email == email


def gen_email():
    uname = ''.join([random.choice(string.ascii_letters) for i in range(6)])
    return f'{uname}@somedomain.com'
