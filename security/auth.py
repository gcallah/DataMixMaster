"""
Authorize user to update a resource.
Will connect to our db to authenticate...
for now we just have a single OK phrase,
since we just have a single use case.
"""
from common.constants import CREATE_DATE
import common.time_fmts as tfmt

import backendcore.data.db_connect as dbc

import security.sec_manager as scm

MIN_PHRASE_LEN = 12
TEST_GOOD_PHRASE = 'Come on, Beanie!'
AUTH_COLLECTION = 'auth_keys'
KEY = 'key'
USER = 'user'
EXPIRE_DATE = 'expire_date'
FEATURE = 'feature'

ADD_DSRC = scm.ADD_DSRC

FEATURES = [ADD_DSRC]  # just one as of now

AUTH_DB = dbc.USER_DB  # in case we ever move it!


def fetch_by_auth_key(auth_key: str, user: str):
    """
    Fetch a record based upon a unique auth key.
    """
    print(f'Fetching {auth_key} for {user}')
    db_nm = dbc.setup_connection(AUTH_DB)
    print(f'{db_nm=}')
    return dbc.fetch_one(db_nm, AUTH_COLLECTION,
                         filters={KEY: auth_key, USER: user})


def is_valid_auth_key(auth_key):
    """
    Capture our requirements here.
    """
    if not isinstance(auth_key, str):
        return False
    if len(auth_key) < MIN_PHRASE_LEN:
        return False
    return True


def is_valid_feature(feature):
    return feature in FEATURES


def del_auth_key_by_id(_id: str):
    db_nm = dbc.setup_connection(AUTH_DB)
    return dbc.del_by_id(db_nm, AUTH_COLLECTION, _id)


def add_auth_key(auth_key: str, user: str,
                 expire_date=None, feature=ADD_DSRC):
    """
    Add an auth key and return the object id, or
    None if we fail.
    """
    if not is_valid_auth_key(auth_key):
        return None
    # we may want to validate user exists, but we need to think it
    # through carefully!
    if not is_valid_feature(feature):
        return None
    db_nm = dbc.setup_connection(AUTH_DB)
    return dbc.insert_doc(db_nm, AUTH_COLLECTION, {KEY: auth_key, USER: user,
                                                   CREATE_DATE:
                                                   tfmt.get_today(),
                                                   EXPIRE_DATE: None, FEATURE:
                                                   feature})


def key_exists(auth_key: str, user: str):
    """
    Is this auth key already in the user DB?
    Returns True is so, else False.
    """
    print('Fetching by auth key.')
    return fetch_by_auth_key(auth_key, user) is not None


def phrase_ok(feature, phrase, user):
    # In the future, we will handle this differently.
    # So don't eliminate it and call `key_exists` instead!
    return key_exists(phrase, user)
