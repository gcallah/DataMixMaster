"""
Contains user password utilities.
"""
from hashlib import sha256

import werkzeug.exceptions as wz
import uuid
import typing

import data.users as mdb_usr
import user_auth.utils as utils
from user_auth.models import User
from user_auth.settings import PW_RESET_TOK_TTL

import data.users as usr
from common import log


def hash_pw(salt: str, pw: str) -> str:
    """
    Hashes password.
    """
    salted_password = pw + salt
    return sha256(salted_password.encode('utf-8')).hexdigest()


def correct_pw(email: str, pw: str) -> True:
    """
    Checks that the user's entered password is correct.
    """
    valid_sqlite = _sqlite_valid_pw(email, pw)
    valid_mongo = _mongo_valid_pw(email, pw)
    return valid_sqlite and valid_mongo


def pw_matches(password_hash, password, salt):
    return password_hash == hash_pw(salt, password)


def _mongo_valid_pw(email: str, pw: str):
    user = usr.fetch_user(email)
    if not user:
        return False
    return pw_matches(
        user[mdb_usr.PASSWD],
        pw,
        user[mdb_usr.SALT],
    )


def _sqlite_valid_pw(email: str, pw: str):
    user = User.get(email)
    if not user:
        return False
    return pw_matches(user.password, pw, user.salt)


def create_pw_reset_token(email: str) -> \
        typing.Tuple[typing.Optional[str], typing.Optional[int]]:
    """
    Generates a password reset token and saves it to the user.
    """
    token = _gen_token()
    salt = utils.gen_salt()
    user = User.get(email)
    if not user:
        return None
    user.pw_reset_salt = salt
    user.pw_reset_tok_issue_time = utils.now()
    user.pw_reset_tok = hash_pw(salt, token)
    user.save()

    # TODO: password reset logic should be handled
    # in the user auth package.
    usr.update_pw_reset(email, salt, token)  # push to mongo instance
    return token


def _gen_token() -> str:
    return str(uuid.uuid4())


def reset_pw(email: str, token: str, new_pw: str):
    """
    Resets the user's password.
    """
    if not _valid_reset_tok(email, token):
        raise wz.Unauthorized("Invalid authorization token.")
    user = User.get(email=email)
    salt = utils.gen_salt()
    user.password = hash_pw(salt, new_pw)
    user.salt = salt
    _nullify_pw_reset_token(user)
    if _valid_reset_tok(email, token, True):
        # TODO: figure out how to pass email
        #       into user_id field on mongo inst
        usr.update_pw(email, salt, new_pw)
    else:
        log.log_info("Mongo has tried to reset invalid password token")
    user.save()


def _nullify_pw_reset_token(user):
    user.pw_reset_tok = None
    user.pw_reset_salt = None
    user.pw_reset_tok_issue_time = None


def _valid_reset_tok(email: str, token: str, is_mongo=False) -> bool:
    if is_mongo:
        return usr.valid_reset_tok(email, token)
    else:
        user = User.get(email=email)
        if not user.pw_reset_tok or not user.pw_reset_tok_issue_time:
            return False
        if hash_pw(user.pw_reset_salt, token) != user.pw_reset_tok:
            return False
        return not _reset_tok_expired(user)


def _reset_tok_expired(user):
    return utils.now() - user.pw_reset_tok_issue_time > PW_RESET_TOK_TTL
