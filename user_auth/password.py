"""
Contains user password utilities.
"""
from hashlib import sha256

import uuid
import user_auth.utils as utils
from user_auth.settings import PW_RESET_TOK_TTL

import data.users as usr


def hash_str_and_salt(targ_str: str, salt: str) -> str:
    """
    Hashes a string along with some salt.
    """
    if not isinstance(targ_str, str):
        raise TypeError(f'Target string must be a string: {targ_str=}')
    if not isinstance(salt, str):
        raise TypeError(f'Salt must be a string: {salt=}')
    if not targ_str:
        raise ValueError('Target string cannot be an empty string.')
    salted_str = targ_str + salt
    print(f'{salted_str=}')
    encoded_str = salted_str.encode('utf-8')
    print(f'{encoded_str=}')
    sha_hash = sha256(salted_str.encode('utf-8'))
    hex_str = sha_hash.hexdigest()
    print(f'{hex_str=}')
    return sha256(salted_str.encode('utf-8')).hexdigest()


def correct_pw(email: str, pw: str) -> True:
    """
    Checks that the user's entered password is correct.
    """
    user = usr.fetch_user(email)
    if not user:
        return False
    return pw_matches(
        user[usr.PASSWD],
        pw,
        user[usr.SALT],
    )


def pw_matches(password_hash, password, salt):
    return password_hash == hash_str_and_salt(password, salt)


def create_pw_reset_token(email: str):
    """
    Generates a password reset token and saves it to the user.
    """
    if not usr.user_exists(email):
        return None
    token = _gen_token()
    salt = utils.gen_salt()
    hashed_token = hash_str_and_salt(token, salt)
    usr.update_pw_reset_token(email, salt, hashed_token)
    return token


def _gen_token() -> str:
    return str(uuid.uuid4())


def reset_pw(email: str, token: str, new_pw: str):
    """
    Resets the user's password.
    """
    if not _valid_reset_tok(email, token):
        raise ValueError("Invalid authorization token.")
    salt = utils.gen_salt()
    hashed_pw = hash_str_and_salt(new_pw, salt)
    usr.update_pw(email, salt, hashed_pw)


def _valid_reset_tok(email: str, token: str) -> bool:
    user = usr.fetch_user(email)
    if not user:
        return False
    pw_res_tok = user.get(usr.PW_RES_TOK)
    issue_time = user.get(usr.PW_RES_TOK_ISS_TIME)
    salt = user.get(usr.PW_RES_SALT)
    if not pw_res_tok or not issue_time or not salt:
        return False
    hashed_token = hash_str_and_salt(token, salt)
    if hashed_token != pw_res_tok:
        return False
    return utils.now() - issue_time <= PW_RESET_TOK_TTL
