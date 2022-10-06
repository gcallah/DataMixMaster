"""
This is our interface to our user data.
"""
from datetime import datetime
# import common.log as lg
import common.time_fmts as tfmt

import data.db_connect as dbc


SUCCESS = 0
EMAIL_EXISTS = -1
EMAIL_DOESNT_EXIST = -2

USER_COLLECT = 'users'
FIRST_NM = 'first_name'
LAST_NM = 'last_name'
EMAIL = 'email'
SALT = 'salt'
PASSWD = 'password'
ORG = 'org'
KEY = 'key'
NUM_LOGINS = 'num_logins'
LAST_LOGIN = 'last_login'
ISSUE_TIME = 'issue_time'
PW_RES_TOK = 'pw_reset_tok'
PW_RES_TOK_ISS_TIME = 'pw_reset_tok_issue_time'
PW_RES_SALT = 'pw_reset_salt'
PAY_PROV_ID = 'pay_prov_id'
PAY_PROV_SID = 'pay_prov_session_id'
PAY_PROV_USER_ID = 'pay_prov_user_id'


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.USER_DB)


def now():
    return datetime.utcnow()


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
                        LAST_LOGIN: tfmt.get_today(),
                        ISSUE_TIME: tfmt.get_today(),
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
    return user is not None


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
                   ISSUE_TIME, now())


def update_pw_reset_token(email: str, salt: str, hashed_token: str):
    """
    Updates password resets for a given user email
    """
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_SALT, salt)
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK, hashed_token)
    # TODO: this code should not decide the issue time -
    # that's the user auth code's responsibility
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK_ISS_TIME, now())
    return hashed_token, email


def update_pw(email, salt, hashed_pw):
    """
    Updates a user's password (given an email)
    and then nullifies the reset salt/token/issue_time
    """
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   SALT, salt)
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PASSWD, hashed_pw)
    # nullify
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_SALT, "")
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK, "")
    dbc.update_fld(db_nm, USER_COLLECT, {EMAIL: email},
                   PW_RES_TOK_ISS_TIME, "")


def update_pay_prov_sid(email, session_id):
    return dbc.update_fld(
        db_nm,
        USER_COLLECT,
        {EMAIL: email},
        PAY_PROV_SID,
        session_id
    )


def clear_pay_prov_sid(sid):
    assert isinstance(sid, str)
    return dbc.update_fld(
        db_nm,
        USER_COLLECT,
        {PAY_PROV_SID: sid},
        PAY_PROV_SID,
        None
    )


def update_pay_prov_user_id(sid: str, pay_prov_user_id: str):
    """
    Identifies a user by his session id and sets his payment provider id.
    """
    return dbc.update_fld(
        db_nm,
        USER_COLLECT,
        {PAY_PROV_SID: sid},
        PAY_PROV_USER_ID,
        pay_prov_user_id,
    )


TEST_EMAIL = 'test_user@koukoudata.com'
TEST_PAY_PROV_SID = 'test pay prov sid'


def create_test_user():
    return create_user(
        TEST_EMAIL,
        'test',
        'user',
        # NOTE: this password isn't hashed
        # so this test user won't have a valid password
        'a password',
        'a salt',
        'an org'
    )


def create_test_user_with_pay_prov_sid(sid=TEST_PAY_PROV_SID):
    create_user(
        TEST_EMAIL,
        'test',
        'user',
        # NOTE: this password isn't hashed
        # so this test user won't have a valid password
        'a password',
        'a salt',
        'an org'
    )
    dbc.update_fld(
        db_nm,
        USER_COLLECT,
        {EMAIL: TEST_EMAIL},
        PAY_PROV_SID,
        sid,
    )
