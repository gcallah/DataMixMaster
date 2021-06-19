"""
Contains user password utilities.
"""
from hashlib import sha256

from exceptions.exceptions import InvalidPassword
from user_auth.models import User


def hash_pw(salt: str, pw: str) -> str:
    """
    Hashes password.
    """
    salted_password = pw + salt
    return sha256(salted_password.encode('utf-8')).hexdigest()


def valid_pw(email: str, pw: str) -> True:
    """
    Checks that the user's entered password is valid. Raises an error if
    the password is invalid.

    Raises
    ------
    InvalidPassword
    """
    user = User.get(email)
    if user.password != hash_pw(user.salt, pw):
        raise InvalidPassword("Invalid password.")
