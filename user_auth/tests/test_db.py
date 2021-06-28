# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Tests user_auth/db.py.
"""
from sqlalchemy import select

from user_auth.models import User
from user_auth.tests.helpers import gen_email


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
    stmt = select(User).where(User.email == email)
    res = session.execute(stmt).all()
    assert len(res[0]) == 1
    assert res[0].User.email == email
