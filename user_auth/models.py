"""
File contains all the models for our User Auth service.
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base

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
