"""
This is our interface to our tier data.
"""
import backendcore.data.db_connect as dbc
import data.price as prc

SUCCESS = 0
TIER_EXISTS = -1
TIER_DOESNT_EXIST = -2


TIER_COLLECT = 'tier'

TIER_ID = 'tier_id'
PRICE_ID = 'price_id'
PAY_PROV_ID = 'pay_prov_id'
TIER_NM = 'name'


def fetch_tier(tier_id: str):
    """
    Emails must be unique in our db, so we can fetch a unique
    record based on just email.
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.fetch_one(db_nm, TIER_COLLECT,
                         filters={TIER_ID: tier_id})


def fetch_price_by_tier(tier_id: str):
    tier = fetch_tier(tier_id)
    if not tier:
        return TIER_DOESNT_EXIST
    return prc.fetch_price(tier.get(PRICE_ID))


def tier_exists(tier_id: str):
    return fetch_tier(tier_id) is not None


def del_tier(tier_id: str):
    """
    Deletes a tier.
    If the tier doesn't exist,
        return PRICE_DOESNT_EXIST.
    Otherwise, return SUCCESS
    """
    if not tier_exists(tier_id):
        return TIER_DOESNT_EXIST
    else:
        db_nm = dbc.setup_connection(dbc.USER_DB)
        dbc.del_one(db_nm, TIER_COLLECT,
                    {TIER_ID: tier_id})
        return SUCCESS


def create_tier(tier_id: str, price_id: str, pay_prov_id: str, tier_nm: str):
    """
    Creates a new tier.
    If the tier name exists, return TIER_EXISTS.
    Otherwise, return SUCCESS
    """
    if tier_exists(tier_id):
        return TIER_EXISTS
    else:
        db_nm = dbc.setup_connection(dbc.USER_DB)
        return dbc.insert_doc(db_nm, TIER_COLLECT,
                              {TIER_ID: tier_id,
                               PRICE_ID: price_id,
                               PAY_PROV_ID: pay_prov_id,
                               TIER_NM: tier_nm})
