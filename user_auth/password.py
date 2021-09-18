"""
Contains user password utilities.
"""
from hashlib import sha256

import werkzeug.exceptions as wz
import uuid

from user_auth.models import User

INVALID_PW_MSG = "Invalid password."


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
        raise wz.Unauthorized(INVALID_PW_MSG)


def create_pw_reset_token(email: str) -> str:
    """
    Generates a password reset token and saves it to the user.
    """
    token = str(uuid.uuid4())
    from user_auth.signup import _gen_salt
    salt = _gen_salt()
    user = User.get(email)
    user.pw_reset_salt = salt
    user.pw_reset_tok = hash_pw(salt, token)
    user.save()
    return token
