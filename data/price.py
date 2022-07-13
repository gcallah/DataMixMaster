"""
This is our interface to our tier data.
"""
import data.db_connect as dbc

SUCCESS = 0
PRICE_EXISTS = -1

db_nm = dbc.get_db_variant('userDB')
PRICE_COLLECT = 'price'

PRICE_NM = 'price_nm'
AMT_CENTS = 'amt_cents'
PAY_PROV_ID = 'payment_provider_id'


def fetch_price(price_nm: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    return dbc.fetch_one(db_nm, PRICE_COLLECT,
                         filters={PRICE_NM: price_nm})


def price_exists(price_nm: str):
    return fetch_price(price_nm) is not None


def create_price(price_nm: str, amt_cents: int, payment_provider_id: str):
    """
    Creates a new price.
    If the user email exists, return PRICE_EXISTS.
    Otherwise, return SUCCESS
    """
    # TODO: check existence
    # if price_exists(email):
    #     return PRICE_EXISTS
    # else:
    dbc.insert_doc(db_nm, PRICE_COLLECT,
                   {PRICE_NM: price_nm,
                    AMT_CENTS: amt_cents,
                    PAY_PROV_ID: payment_provider_id})
    return SUCCESS
