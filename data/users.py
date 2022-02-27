"""
This is our interface to our user data.
"""
import uuid
import os

import common.log as lg

import data.db_connect as dbc


SUCCESS = 0
EMAIL_EXISTS = -1
EMAIL_DOESNT_EXIST = -2


db_nm = dbc.get_db_variant('userDB')
USER_COLLECT = 'users'
EMAIL = 'email'
PASSWD = 'passwd'
KEY = 'key'
USE_MONGO = os.environ.get('USE_MONGO', False)

if USE_MONGO:
    dbc.connectDB()


def _gen_key():
    """
    Get a new key for a new user.
    What it is used for is no business of ours!
    """
    return str(uuid.uuid4())


def fetch_user(user_email):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    return dbc.fetch_one(db_nm, USER_COLLECT,
                         filters={EMAIL: user_email})


def create_user(email: str, passwd: str):
    """
    Creates a new user.
    If the user email exists, return EMAIL_EXISTS.
    Otherwise, return SUCCESS
    """
    if user_exists(email):
        return EMAIL_EXISTS
    else:
        new_key = _gen_key()
        dbc.insert_doc(db_nm, USER_COLLECT,
                       {EMAIL: email,
                        PASSWD: passwd,
                        KEY: new_key})
        return SUCCESS


def del_user(email: str, passwd: str):
    """
    Deletes a user.
    If the user email doesn't exist,
        return EMAIL_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not user_exists(email):
        return EMAIL_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, USER_COLLECT,
                    {EMAIL: email,
                     PASSWD: passwd})
        return SUCCESS


def user_exists(user_email: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    user = fetch_user(user_email)
    lg.log_debug(f"{user=}")
    return user is not None


def are_creds_ok(user_email: str, passwd: str):
    """
    Is this password for this user valid?
    Here is where we can put salt, pepper, and
    whatever other fancy spices we want!
    Right now it is just a straight compare.
    """
    user = fetch_user(user_email)
    lg.log_debug(f"{user=}")
    if user is None:
        return False
    return user.get(PASSWD, None) == passwd


def get_user_key(user_email: str, passwd: str):
    """
    Return a key this user can use to "stay logged in."
    (Whatever the app decides that means.)
    Return None if bad credentials.
    """
    if are_creds_ok(user_email, passwd):
        user = fetch_user(user_email)
        return user.get(KEY, None)
    else:
        return None
