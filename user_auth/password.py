"""
Contains user password utilities.
"""
from hashlib import sha256

from user_auth.models import User


def hash_pw(salt: str, pw: str) -> str:
    """
    Hashes password.
    """
    salted_password = pw + salt
    return sha256(salted_password.encode('utf-8')).hexdigest()


def valid_pw(user: User, pw: str) -> bool:
    """
    Checks that the user's entered password is valid.
    """
    return user.password == hash_pw(user.salt, pw)
