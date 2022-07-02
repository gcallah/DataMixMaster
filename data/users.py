"""
This is our interface to our user data.
"""
import common.log as lg

import data.db_connect as dbc
from user_auth.password import hash_pw
import user_auth.utils as utils
from user_auth.settings import PW_RESET_TOK_TTL


SUCCESS = 0
EMAIL_EXISTS = -1
EMAIL_DOESNT_EXIST = -2

db_nm = dbc.get_db_variant('userDB')
USER_COLLECT = 'users'
FIRST_NM = 'first_name'
LAST_NM = 'last_name'
EMAIL = 'email'
SALT = 'salt'
PASSWD = 'password'
ORG = 'org'
KEY = 'key'
NUM_LOGINS = 'num_logins'
ISSUE_TIME = 'issue_time'
PW_RES_TOK = 'pw_reset_tok'
PW_RES_TOK_ISS_TIME = 'pw_reset_tok_issue_time'
PW_RES_SALT = 'pw_reset_salt'

dbc.connectDB()


def fetch_user(user_email: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    return dbc.fetch_one(db_nm, USER_COLLECT,
                         filters={EMAIL: user_email})


def fetch_user_by_key(new_key):
    """
    Fetch a user by their key (helper for auth_key)
    """
    return dbc.fetch_one(db_nm, USER_COLLECT,
                         filters={KEY: new_key})


def create_user(email: str, firstname: str, lastname: str,
                passwd: str, salt: str, org: str):
    """
    Creates a new user.
    If the user email exists, return EMAIL_EXISTS.
    Otherwise, return SUCCESS
    """
    if user_exists(email):
        return EMAIL_EXISTS
    else:
        dbc.insert_doc(db_nm, USER_COLLECT,
                       {EMAIL: email,
                        FIRST_NM: firstname,
                        LAST_NM: lastname,
                        PASSWD: passwd,
                        SALT: salt,
                        ORG: org,
                        KEY: "",
                        NUM_LOGINS: 0,
                        ISSUE_TIME: "",
                        PW_RES_TOK: "",
                        PW_RES_TOK_ISS_TIME: "",
                        PW_RES_SALT: ""})
        # TODO: check if empty string is proper default
        #       datetime that wont break auth_key
        return SUCCESS


def del_user(email: str):
    """
    Deletes a user.
    If the user email doesn't exist,
        return EMAIL_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not user_exists(email):
        return EMAIL_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, USER_COLLECT,
                    {EMAIL: email})
        # Note: since emails are unique we
        # dont need to filter for password
        return SUCCESS


def user_exists(user_email: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    user = fetch_user(user_email)
    lg.log_debug(f"{user=}")
    return user is not None


def are_creds_ok(user_email: str, passwd: str):  # noqa CFQ004
    """
    Is this password/email/names/org for this user valid?
    Here is where we can put salt, pepper, and
    whatever other fancy spices we want!
    Right now it is just a straight compare.
    """
    if user_email is None:
        return False
    if passwd is None:
        return False
    user = fetch_user(user_email)
    lg.log_debug(f"{user=}")
    if user is None:
        return False
    if user.get(FIRST_NM, None) is None:
        return False
    if user.get(LAST_NM, None) is None:
        return False
    if user.get(SALT, None) is None:
        return False
    if user.get(ORG, None) is None:
        return False
    if not is_passwd_valid(user_email, passwd):
        print('password is invalid')
        # checks that salt hashes password
        return False
    if len(dbc.select(db_nm, USER_COLLECT, {EMAIL: user_email})) > 1:
        print('multiple found')
        # Note: select is fetch_all
        # checks that the user's email is unique
        return False
    return True


def get_user_key(email: str):
    """
    Return a key this user can use to "stay logged in."
    (Whatever the app decides that means.)
    Return None if bad credentials.
    """
    user = fetch_user(email)
    if user:
        return user.get(KEY, "")
    else:
        return ''


def incr_login(email: str):
    """
    adds 1 to the user's login counter
    """
    user = fetch_user(email)
    if user and NUM_LOGINS in user:
        dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                       NUM_LOGINS, user.get(NUM_LOGINS, 0) + 1)


def update_key(email: str, new_key):
    """
    helper for updating a user's given login key
    """
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   KEY, new_key)
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   ISSUE_TIME, utils.now())
    # TODO: check if utils.now() is proper default


def is_passwd_valid(email: str, pw: str) -> True:
    """
    Checks that the user's entered password is valid. Returns false if
    the password is invalid.
    """
    user = fetch_user(email)
    if user.get(PASSWD, None) != hash_pw(user.get(SALT, "0"), pw):
        return False
    return True


def update_pw_reset(email: str, salt, token):
    """
    Updates password resets for a given user email
    """
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_SALT, salt)
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK, hash_pw(salt, token))
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK_ISS_TIME, utils.now())
    # mirrors user_auth.password.create_pw_reset_token()
    return token, email


def update_pw(email, salt, new_pw):
    """
    Updates a user's password (given an email)
    and then nullifies the reset salt/token/issue_time
    """
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   SALT, salt)
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PASSWD, hash_pw(salt, new_pw))
    # nullify
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_SALT, "")
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK, "")
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK_ISS_TIME, "")


def valid_reset_tok(email, token):  # noqa CFQ004
    """
    Returns True if all True (else False)
    - password reset token is not ""
    - token issue time is not ""
    - user's password reset token matches param(token)
    - token elapse time < PW_RESET_TOK_TTL
    """
    # Note: check's string to avoid user.id issue with fetches
    if not isinstance(email, str) or not user_exists(email):
        return False
    user = fetch_user(email)
    if not user.get(PW_RES_TOK, "") or not user.get(PW_RES_TOK_ISS_TIME, ""):
        return False
    if hash_pw(user.get(PW_RES_SALT, ""), token) != user.get(PW_RES_TOK, ""):
        return False
    if (utils.now() - user.get(PW_RES_TOK_ISS_TIME, "")) > PW_RESET_TOK_TTL:
        return False
    return True
