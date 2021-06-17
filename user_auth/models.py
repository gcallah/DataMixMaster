# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
File contains all the models for our User Auth service.
"""

from sqlalchemy import Column, Integer, String, DateTime, select
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import declarative_base, sessionmaker

from user_auth.db import engine

Base = declarative_base()
Session = sessionmaker(bind=engine)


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

    @classmethod
    def get(cls, email: str):
        """
        Gets a user by email.
        """
        session = Session()
        stmt = select(cls).where(cls.email == email)
        try:
            res = session.execute(stmt).one()
        except NoResultFound:
            return None
        return res.User
