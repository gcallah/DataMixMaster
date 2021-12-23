# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
File contains all the models for our User Auth service.
"""
import typing as typ

from sqlalchemy import (
    Column, Integer, String, DateTime, select, ForeignKey, update
)
from sqlalchemy.orm import declarative_base, relationship

from user_auth.db import Session

Base = declarative_base()


AMT_CENTS = 'amt_cents'
PAY_PROV_ID = 'payment_provider_id'
NAME = 'name'
DEF_TIER_ID = 0

# User Fields
ID = 'id'
FIRST_NM = 'first_name'
LAST_NM = 'last_name'
EMAIL = 'email'
NUM_LOGINS = 'num_logins'
PASSWORD = 'password'
ORG = 'org'
SALT = 'salt'
KEY = 'key'
ISSUE_TIME = 'issue_time'
NUM_LOGINS = 'num_logins'
PW_RES_TOK = 'pw_reset_tok'
PW_RES_TOK_ISS_TIME = 'pw_reset_tok_issue_time'
PW_RES_SALT = 'pw_reset_salt'
PAY_PROV_SESSION_ID = 'pay_prov_session_id'
USR_PAY_PROV_ID = 'pay_prov_id'
TIER_ID = 'tier_id'

PUB_USER_FIELDS = [FIRST_NM, LAST_NM, EMAIL, NUM_LOGINS, USR_PAY_PROV_ID]

ALL_USER_FIELDS = PUB_USER_FIELDS + [
    ID, PASSWORD, ORG,
    SALT, KEY, ISSUE_TIME, NUM_LOGINS, PW_RES_TOK,
    PW_RES_TOK_ISS_TIME, USR_PAY_PROV_ID,
    PW_RES_SALT, PAY_PROV_SESSION_ID, TIER_ID
]


def get_user_json(email: str) -> dict:
    """
    Returns a dictionary representing a user.
    """
    with Session() as session:
        row = session.execute(
            select(User).where(User.email == email)
        ).fetchone()
        if not row or not row.User:
            raise Exception(f"No user found with email {email}.")
        return _user_row_dict(row)


def _user_row_dict(row, all_fields=False) -> dict:
    """
    Returns a dict from a SQLAlechemy result row.
    """
    if all_fields:
        return {x: _get_user_attr_json(row.User, x) for x in ALL_USER_FIELDS}
    else:
        return {x: _get_user_attr_json(row.User, x) for x in PUB_USER_FIELDS}


def _get_user_attr_json(user, attr_nm):
    """
    Returns attribute in json-friendly format.
    """
    attr = getattr(user, attr_nm)
    if attr is None:
        return None
    if type(attr) in [int, str, float]:
        return attr
    return str(attr)


def get_all_users_json(all_fields=False) -> list:
    """
    Returns all users as a JSON list.

    If all_fields is True, then return all fields for all users in DB.
    """
    with Session() as session:
        return [
            _user_row_dict(row, all_fields)
            for row in list(session.execute(select(User)).fetchall())
        ]


def set_pay_prov_sid(email: str, session_id: str):
    """
    Updates a user's session id.
    """
    with Session() as session:
        session.execute(
            update(User).
            where(User.email == email).
            values(pay_prov_session_id=session_id)
        )
        session.commit()


def set_user_pay_prov_id(sid: str, user_pay_prov_id: str):
    """
    Identifies a user by his session id and sets his payment provider id.
    """
    with Session() as session:
        session.execute(
            update(User).
            where(User.pay_prov_session_id == sid).
            values(pay_prov_id=user_pay_prov_id)
        )
        session.commit()


def clear_pay_prov_sid(sid: str):
    """
    Nulls-out a user's session id.
    """
    with Session() as session:
        session.execute(
            update(User).
            where(User.pay_prov_session_id == sid).
            values(pay_prov_session_id=None)
        )
        session.commit()


def get_tier_price_json(tier_id: int) -> typ.Optional[dict]:
    """
    Returns information about the price associated with the Tier.
    """
    with Session() as session:
        stmt = select(Tier).join(
            Price, Tier.price_id == Price.id
        ).where(Tier.id == tier_id)
        res = session.execute(stmt).fetchone()
        if not res:
            # todo: custom exception
            raise Exception("No tier found.")
        price = res.Tier.price
        if not price:
            # todo: write test
            return None
        ret = {
            ID: price.id,
            AMT_CENTS: price.amt_cents,
            PAY_PROV_ID: price.payment_provider_id
        }
    return ret


def get_tier_by_ppid(ppid: str):
    """
    Get a tier by its payment provider id.
    """
    with Session() as session:
        res = session.execute(
            select(Tier).where(Tier.pay_prov_id == ppid)
        ).fetchone()
        if not res or not res.Tier:
            # todo: custom exception
            raise Exception("No tier found.")
        ret = {
            ID: res.Tier.id,
            NAME: res.Tier.name,
        }
    return ret


def set_user_tier(user_ppid, tier_id):
    with Session() as session:
        session.execute(
            update(User).
            where(User.pay_prov_id == user_ppid).
            values(tier_id=tier_id)
        )
        session.commit()


def cancel_user_subscription(user_ppid):
    set_user_tier(user_ppid, DEF_TIER_ID)


class BaseMixin:
    """
    Contains methods useful for all of our model classes.
    """
    def save(self):
        """
        Inserts/Updates ORM object into the DB.
        """
        with Session() as session:
            session.add(self)
            session.commit()
            session.expunge(self)
        return self

    @classmethod
    def get(cls, id_):
        """
        Loads an ORM object from the DB.
        """
        with Session() as session:
            res = session.execute(
                select(cls).where(cls.id == id_)
            ).fetchone()
        return getattr(res, cls.__name__)


class Price(Base, BaseMixin):
    """
    Table holding our subscription price information.
    """
    __tablename__ = 'price'

    id = Column(Integer, primary_key=True, nullable=False)
    amt_cents = Column(Integer)
    payment_provider_id = Column(String)

    tier = relationship("Tier", back_populates="price", uselist=False)


DEF_TIER_ABBR = 'def_abbr'
DEF_TIER_NM = 'default tier name'


class Tier(Base, BaseMixin):
    """
    Table of our subscription tiers, privileges, and prices.
    """
    __tablename__ = 'tier'

    id = Column(Integer, primary_key=True, nullable=False)
    price_id = Column(Integer, ForeignKey('price.id'), unique=True)
    name = Column(String,
                  default=DEF_TIER_NM,
                  server_default=DEF_TIER_NM,
                  nullable=False,
                  unique=True)
    pay_prov_id = Column(String)
    price = relationship("Price", back_populates="tier")


class User(Base, BaseMixin):
    """
    Table of our client users.
    """
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    org = Column(String, nullable=True)
    salt = Column(String, nullable=False)
    key = Column(String)
    issue_time = Column(DateTime)
    num_logins = Column(Integer, default=0, server_default='0', nullable=False)
    pw_reset_tok = Column(String)
    pw_reset_tok_issue_time = Column(DateTime)
    pw_reset_salt = Column(String)
    pay_prov_session_id = Column(String)
    pay_prov_id = Column(String)  # todo: make unique?
    tier_id = Column(Integer, ForeignKey('tier.id'))

    def __repr__(self):
        return f"""
           User(id={self.id},
                email={self.email},
                first_name={self.first_name},
                last_name={self.last_name})
        """

    def incr_login(self):
        """
        Increments login count by one.

        TODO: concurrency safety
        """
        self.num_logins += 1
        self.save()

    @classmethod
    def get(cls,
            email: typ.Optional[str] = None,
            key: typ.Optional[str] = None,
            user_id: typ.Optional[int] = None):
        """
        Gets a user by email. Returns it outside of a SQLAlchemy session.
        """
        with Session() as session:
            stmt = cls._get_select_stmt(email, key, user_id)
            res = session.execute(stmt).fetchone()
            if res:
                ret = res.User
                session.expunge(ret)
            else:
                ret = None
        return ret

    @classmethod
    def _get_select_stmt(
            cls,
            email: typ.Optional[str],
            key: typ.Optional[str],
            user_id: typ.Optional[int]
    ):
        if email:
            return cls._select_by_email_stmt(email)
        elif key:
            return cls._select_by_key_stmt(key)
        elif user_id:
            return cls._select_by_user_id_stmt(user_id)
        else:
            raise Exception("Expected email or key when getting a user."
                            "Received neither.")

    @classmethod
    def _select_by_email_stmt(cls, email):
        return select(cls).where(cls.email == email.lower())

    @classmethod
    def _select_by_key_stmt(cls, key):
        return select(cls).where(cls.key == key)

    @classmethod
    def _select_by_user_id_stmt(cls, user_id):
        return select(cls).where(cls.id == user_id)
