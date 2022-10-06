"""
Authorize user to update a resource.
Will connect to our db to authenticate...
for now we just have a single OK phrase,
since we just have a single use case.
"""
import data.db_connect as dbc

TEST_RESOURCE = 'Test'
TEST_GOOD_PHRASE = 'Come on, Beanie!'
AUTH_COLLECTION = 'auth_keys'
KEY = 'key'
USER = 'user'
CREATE_DATE = 'create_date'
EXPIRE_DATE = 'expire_date'
FEATURE = 'feature'


def fetch_auth_key(auth_key: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.fetch_one(db_nm, AUTH_COLLECTION,
                         filters={KEY: auth_key})


def key_exists(auth_key: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    return fetch_auth_key(auth_key) is not None


def phrase_ok(resource, phrase):
    # In the future, maybe we handle this differently.
    return key_exists(phrase)
