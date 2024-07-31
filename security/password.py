"""
Contains user password functions.
We must devise a time strategy so we use a uniform timezone
for all datetime objects.
"""
from hashlib import sha256

import uuid

import backendcore.users.query as usr
import backendcore.security.utils as utl

import emailer.pw_reset as pwr

from backendcore.security.settings import PW_RESET_TOK_TTL


def hash_str_and_salt(str_to_hash: str, salt: str) -> str:
    """
    Hashes a string along with some salt.
    """
    if not isinstance(str_to_hash, str):
        raise TypeError('String to hash must be a string: '
                        + f'{type(str_to_hash)=}')
    if not isinstance(salt, str):
        raise TypeError(f'Salt must be a string: {type(salt)=}')
    if not str_to_hash:
        raise ValueError('String to hash cannot be empty.')
    salted_str = str_to_hash + salt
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
    salt = utl.gen_salt()
    hashed_token = hash_str_and_salt(token, salt)
    usr.update_pw_reset_token(email, salt, hashed_token)
    return token


def send_pw_reset(tok, email, base_url=None):
    pwr.send_pw_reset(tok, email, PW_RESET_TOK_TTL.seconds,
                      base_url=base_url)


def _gen_token() -> str:
    return str(uuid.uuid4())


def reset_pw(email: str, token: str, new_pw: str):
    """
    Resets the user's password.
    """
    if not is_valid_reset_tok(email, token):
        raise ValueError("Invalid authorization token.")
    salt = utl.gen_salt()
    hashed_pw = hash_str_and_salt(new_pw, salt)
    usr.update_pw(email, salt, hashed_pw)


def is_valid_reset_tok(email: str, token: str) -> bool:
    user = usr.fetch_user(email)
    if not user:
        return False
    pw_res_tok = user.get(usr.PW_RES_TOK)
    issue_dt = utl.naive_dt_from_db(usr.PW_RES_TOK_ISS_TIME, user)
    salt = user.get(usr.PW_RES_SALT)
    if not pw_res_tok or not salt:
        return False
    hashed_token = hash_str_and_salt(token, salt)
    if hashed_token != pw_res_tok:
        return False
    print(f'{utl.naive_now()=}')
    print(f'{issue_dt=}')
    return utl.naive_now() - issue_dt <= PW_RESET_TOK_TTL
