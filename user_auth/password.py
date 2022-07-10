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
    return _mongo_valid_pw(email, pw)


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
    hashed_token = hash_pw(salt, token)
    user.pw_reset_salt = salt
    user.pw_reset_tok_issue_time = utils.now()
    user.pw_reset_tok = hashed_token
    user.save()
    # TODO: password reset logic should be handled
    # in the user auth package.
    usr.update_pw_reset_token(email, salt, hashed_token)
    return token


def _gen_token() -> str:
    return str(uuid.uuid4())


def reset_pw(email: str, token: str, new_pw: str):
    """
    Resets the user's password.
    """
    valid_sqlite = _valid_reset_tok(email, token)
    valid_mongo = _valid_reset_tok(email, token, True)
    if not valid_sqlite or not valid_mongo:
        raise wz.Unauthorized("Invalid authorization token.")
    salt = utils.gen_salt()
    hashed_pw = hash_pw(salt, new_pw)
    user = User.get(email=email)
    user.password = hashed_pw
    user.salt = salt
    _nullify_pw_reset_token(user)
    user.save()
    usr.update_pw(email, salt, hashed_pw)


def _nullify_pw_reset_token(user):
    user.pw_reset_tok = None
    user.pw_reset_salt = None
    user.pw_reset_tok_issue_time = None


def _valid_reset_tok(email: str, token: str, is_mongo=False) -> bool:
    if is_mongo:
        return _mongo_valid_reset_tok(email, token)
    else:
        user = User.get(email=email)
        if not user.pw_reset_tok or not user.pw_reset_tok_issue_time:
            return False
        if hash_pw(user.pw_reset_salt, token) != user.pw_reset_tok:
            return False
        return not _reset_tok_expired(user)


def _mongo_valid_reset_tok(email, token):
    user = usr.fetch_user(email)
    if not user:
        return False
    pw_res_tok = user.get(usr.PW_RES_TOK)
    issue_time = user.get(usr.PW_RES_TOK_ISS_TIME)
    salt = user.get(usr.PW_RES_SALT)
    if not pw_res_tok or not issue_time or not salt:
        return False
    hashed_token = hash_pw(salt, token)
    if hashed_token != pw_res_tok:
        return False
    return utils.now() - issue_time <= PW_RESET_TOK_TTL


def _reset_tok_expired(user):
    return utils.now() - user.pw_reset_tok_issue_time > PW_RESET_TOK_TTL
