"""
This is our interface to our tier data.
"""
import backendcore.data.db_connect as dbc

SUCCESS = 0
PRICE_EXISTS = -1
PRICE_DOESNT_EXIST = -2

PRICE_COLLECT = 'price'

PRICE_ID = 'price_id'
AMT_CENTS = 'amt_cents'
PAY_PROV_ID = 'pay_prov_id'


# For testing
TEST_PRICE_ID = 'test price'
TEST_AMT_CENTS = 20
TEST_PAY_PROV_ID = 'test pay prov id'

NON_EXTANT_PRICE_ID = 'non extant price'


def fetch_price(price_id: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.fetch_one(db_nm, PRICE_COLLECT, filters={PRICE_ID: price_id})


def price_exists(price_id: str):
    return fetch_price(price_id) is not None


def del_price(price_id: str):
    """
    Deletes a price.
    If the price doesn't exist,
        return PRICE_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not price_exists(price_id):
        return PRICE_DOESNT_EXIST
    else:
        db_nm = dbc.setup_connection(dbc.USER_DB)
        dbc.del_one(db_nm, PRICE_COLLECT,
                    {PRICE_ID: price_id})
        return SUCCESS


def create_price(price_id: str, amt_cents: int, payment_provider_id: str):
    """
    Creates a new price.
    If the price name exists, return PRICE_EXISTS.
    Otherwise, return SUCCESS
    """
    if price_exists(price_id):
        return PRICE_EXISTS
    else:
        db_nm = dbc.setup_connection(dbc.USER_DB)
        dbc.insert_doc(db_nm, PRICE_COLLECT,
                       {PRICE_ID: price_id,
                        AMT_CENTS: amt_cents,
                        PAY_PROV_ID: payment_provider_id})
        return SUCCESS
