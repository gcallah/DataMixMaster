"""
Contains user password utilities.
"""
from hashlib import sha256

import werkzeug.exceptions as wz
import uuid
import typing

import user_auth.utils as utils
from user_auth.models import User
from user_auth.settings import PW_RESET_TOK_TTL

INVALID_LOGIN_MSG = "Your email and password combination is invalid."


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
        raise wz.Unauthorized(INVALID_LOGIN_MSG)


def create_pw_reset_token(email: str) -> \
        typing.Tuple[typing.Optional[str], typing.Optional[int]]:
    """
    Generates a password reset token and saves it to the user.
    """
    token = _gen_token()
    salt = utils.gen_salt()
    user = User.get(email)
    if not user:
        return None, None
    user_id = user.id
    user.pw_reset_salt = salt
    user.pw_reset_tok_issue_time = utils.now()
    user.pw_reset_tok = hash_pw(salt, token)
    user.save()
    return token, user_id


def _gen_token() -> str:
    return str(uuid.uuid4())


def reset_pw(user_id: int, token: str, new_pw: str):
    """
    Resets the user's password.
    """
    user = User.get(user_id=user_id)
    if not _valid_reset_tok(user, token):
        raise wz.Unauthorized("Invalid authorization token.")
    salt = utils.gen_salt()
    user.password = hash_pw(salt, new_pw)
    user.salt = salt
    _nullify_pw_reset_token(user)
    user.save()


def _nullify_pw_reset_token(user):
    user.pw_reset_tok = None
    user.pw_reset_salt = None
    user.pw_reset_tok_issue_time = None


def _valid_reset_tok(user: User, token: str) -> bool:
    if not user.pw_reset_tok or not user.pw_reset_tok_issue_time:
        return False
    if hash_pw(user.pw_reset_salt, token) != user.pw_reset_tok:
        return False
    return not _reset_tok_expired(user)


def _reset_tok_expired(user):
    return utils.now() - user.pw_reset_tok_issue_time > PW_RESET_TOK_TTL
