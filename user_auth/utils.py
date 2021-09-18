"""
Contains methods that otherwise have no home.
"""
import string
import secrets

SALT_LEN = 256


def gen_salt() -> str:
    alphanum = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphanum) for _ in range(SALT_LEN))
