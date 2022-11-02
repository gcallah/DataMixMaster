"""
Handles stored reports.
"""
import common.time_fmts as tfmt

import data.db_connect as dbc
import data.users as usr

RPT_COLLECTION = 'reports'
RPT_ID = '_id'
RPT_TEXT = 'rpt_text'
USER = 'user'
CREATE_DATE = 'create_date'
EXPIRE_DATE = 'expire_date'
QRY_PARAMS = 'qry_params'


# In the future, maybe we handle this differently.
db_nm = dbc.setup_connection(dbc.API_DB)


def create_rpt(qry_params: str, user: str, expire_date=None, rpt_text=None):
    rpt = {}
    # We probably should validate the query string somehow.
    rpt[QRY_PARAMS] = qry_params
    if not usr.user_exists(user):
        raise ValueError(f'Invalid {user=}')
    rpt[USER] = user
    rpt[CREATE_DATE] = tfmt.get_today()
    # If we have an expire_date, it must be a date!
    if expire_date and not tfmt.is_valid_date(expire_date):
        raise ValueError(f'Invalid {expire_date=}')
    rpt[EXPIRE_DATE] = expire_date
    rpt[RPT_TEXT] = rpt_text
    return dbc.insert_doc(db_nm, RPT_COLLECTION, rpt)


def del_rpt(rpt_id: str):
    pass
    # return dbc.del_one_by_id(db_nm, RPT_COLLECTION, rpt_id)


def get_rpt_id(rpt: dict):
    return rpt[str(RPT_ID)]


def fetch_rpt(rpt_id: str):
    """
    rpt_id must be unique in our db, so we can fetch a unique
    record based on just rpt_id.
    """
    try:
        return dbc.fetch_by_id(db_nm, RPT_COLLECTION, rpt_id)
    except Exception as err:
        print(err)
        return None


def rpt_exists(rpt_id: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    return fetch_rpt(rpt_id) is not None


def is_rpt_valid(rpt_id: str):
    return rpt_exists(rpt_id)
