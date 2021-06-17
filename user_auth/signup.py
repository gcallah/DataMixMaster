import secrets
import string
from _sha256 import sha256

from exceptions.exceptions import UserAlreadyExists
from user_auth.models import User

SALT_LEN = 256


def signup(email: str, pw: str, fname: str, lname: str):
    """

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
    Returns
    -------
    None

    Raises
    -------
    UserAlreadyExists
    """
    _check_if_exists(email)
    _create_user(email, pw, fname, lname)


def _check_if_exists(email: str):
    if User.get(email):
        raise UserAlreadyExists("A user with that email already exists.")


def _gen_salt():
    alphanum = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphanum) for i in range(SALT_LEN))


def _create_user(email: str, pw: str, fname: str, lname: str):
    """
    Creates a user with a hashed password.
    """
    salt = _gen_salt()
    User(
        email=email.lower(),
        first_name=fname,
        last_name=lname,
        password=_hash_pw(salt, pw),
        salt=salt
    ).save()


def _hash_pw(salt, pw):
    """
    Hashes password.
    """
    salted_password = pw + salt
    return sha256(salted_password.encode('utf-8')).hexdigest()
