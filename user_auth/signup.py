import secrets
import string

from exceptions.exceptions import UserAlreadyExists
from user_auth.login import login
from user_auth.models import User
from user_auth.password import hash_pw

SALT_LEN = 256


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


def _check_if_exists(email: str) -> None:
    if User.get(email):
        raise UserAlreadyExists("A user with that email already exists.")


def _gen_salt() -> str:
    alphanum = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphanum) for _ in range(SALT_LEN))


def _create_user(email: str,
                 pw: str,
                 fname: str,
                 lname: str,
                 org: str = None) -> None:
    """
    Creates a user with a hashed password.
    """
    salt = _gen_salt()
    User(
        email=email.lower(),
        first_name=fname,
        last_name=lname,
        password=hash_pw(salt, pw),
        salt=salt,
        org=org
    ).save()
