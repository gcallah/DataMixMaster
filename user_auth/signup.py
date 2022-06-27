from exceptions.exceptions import UserAlreadyExists

from user_auth.login import login
from user_auth.models import User
from user_auth.password import hash_pw
import user_auth.utils as utils

import data.users as usr
import common.log as lg


def signup(email: str,
           pw: str,
           fname: str,
           lname: str,
           org: str = None) -> str:
    """
    Create user.

    Parameters
    ----------
    email: str
        User's email address.
    pw: str
        User's password.
    fname: str
        User's first name.
    lname: str
        User's last name
    org: str
        User's organization
    Returns
    -------
    auth_key: str
        The user's new authorization key.

    Raises
    -------
    UserAlreadyExists
    """
    _check_if_exists(email)
    _create_user(email, pw, fname, lname, org)
    return login(email, pw)


def _check_if_exists(email: str):
    if sqlite_user := User.get(email):
        lg.log_info(f"User with email {email} already exists in sqlite db.")
    if mongo_user := usr.user_exists(email):
        lg.log_info(f"User with email {email} already exists in mongo db.")
    if sqlite_user or mongo_user:
        raise UserAlreadyExists("A user with that email already exists.")


def _create_user(email: str,
                 pw: str,
                 fname: str,
                 lname: str,
                 org: str = None) -> None:
    """
    Creates a user with a hashed password.
    """
    salt = utils.gen_salt()
    # here we will ALSO create the Mongo user record.
    usr.create_user(email.lower(),
                    fname, lname,
                    hash_pw(salt, pw),
                    salt, org)
    User(
        email=email.lower(),
        first_name=fname,
        last_name=lname,
        password=hash_pw(salt, pw),
        salt=salt,
        org=org
    ).save()
