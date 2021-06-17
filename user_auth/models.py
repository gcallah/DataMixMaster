# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
File contains all the models for our User Auth service.
"""

from sqlalchemy import Column, Integer, String, DateTime, select
from sqlalchemy.orm import declarative_base

from user_auth.db import Session

Base = declarative_base()


class User(Base):
    """
    Table of our client users.
    """
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(Integer, unique=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    salt = Column(String, nullable=False)
    key = Column(String)
    issue_time = Column(DateTime)

    def __repr__(self):
        return f"""
           User(id={self.id},
                email={self.email},
                first_name={self.first_name},
                last_name={self.last_name})
        """

    def save(self):
        """
        Inserts/Updates User in DB.

        Returns
        -------
        user: User
            The user object.
        """
        # todo: test update
        with Session() as session:
            session.add(self)
            session.commit()
            session.expunge(self)
        return self

    @classmethod
    def get(cls, email: str):
        """
        Gets a user by email. Returns it outside of a SQLAlchemy session.
        """
        email = email.lower()
        with Session() as session:
            stmt = select(cls).where(cls.email == email)
            res = session.execute(stmt).fetchone()
            if res:
                ret = res.User
                session.expunge(ret)
            else:
                ret = None
        return ret
