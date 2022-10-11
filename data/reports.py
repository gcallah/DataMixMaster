"""
Handles stored reports.
"""
import common.time_fmts as tfmt

import data.db_connect as dbc
import data.users as usr

RPT_COLLECTION = 'reports'
RPT_ID = '_id'
USER = 'user'
CREATE_DATE = 'create_date'
EXPIRE_DATE = 'expire_date'
QRY_STR = 'qry_str'


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


def create_rpt(qry_str: str, user: str, expire_date=None):
    rpt = {}
    # We probably should validate the query string somehow.
    rpt[QRY_STR] = qry_str
    if not usr.user_exists(user):
        raise ValueError(f'Invalid {user=}')
    rpt[USER] = user
    rpt[CREATE_DATE] = tfmt.get_today()
    # If we have an expire_date, it must be a date!
    if expire_date is not None and not tfmt.is_valid_date(expire_date):
        raise ValueError(f'Invalid {expire_date=}')
    rpt[EXPIRE_DATE] = expire_date
    return dbc.insert_doc(db_nm, RPT_COLLECTION, rpt)


def del_rpt(rpt_id: str):
    pass


def get_rpt_id(rpt: dict):
    return rpt[str(RPT_ID)]


def fetch_rpt(rpt_id: str):
    """
    rpt_id must be unique in our db, so we can fetch a unique
    record based on just rpt_id.
    """
    return dbc.fetch_by_id(db_nm, RPT_COLLECTION, rpt_id)


def rpt_exists(rpt_id: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    return fetch_rpt(rpt_id) is not None


def is_rpt_valid(rpt_id: str):
    return rpt_exists(rpt_id)
