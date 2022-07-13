"""
This is our interface to our tier data.
"""
import data.db_connect as dbc

SUCCESS = 0
PRICE_EXISTS = -1
PRICE_DOESNT_EXIST = -2

PRICE_COLLECT = 'price'

PRICE_NM = 'price_nm'
AMT_CENTS = 'amt_cents'
PAY_PROV_ID = 'payment_provider_id'


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.USER_DB)


def fetch_price(price_nm: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    return dbc.fetch_one(db_nm, PRICE_COLLECT,
                         filters={PRICE_NM: price_nm})


def price_exists(price_nm: str):
    return fetch_price(price_nm) is not None


def del_price(price_nm: str):
    """
    Deletes a price.
    If the price doesn't exist,
        return PRICE_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not price_exists(price_nm):
        return PRICE_DOESNT_EXIST
    else:
        dbc.del_one(db_nm, PRICE_COLLECT,
                    {PRICE_NM: price_nm})
        return SUCCESS


def create_price(price_nm: str, amt_cents: int, payment_provider_id: str):
    """
    Creates a new price.
    If the price name exists, return PRICE_EXISTS.
    Otherwise, return SUCCESS
    """
    if price_exists(price_nm):
        return PRICE_EXISTS
    else:
        dbc.insert_doc(db_nm, PRICE_COLLECT,
                       {PRICE_NM: price_nm,
                        AMT_CENTS: amt_cents,
                        PAY_PROV_ID: payment_provider_id})
        return SUCCESS
