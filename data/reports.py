"""
Handles stored reports.
"""
import data.db_connect as dbc

RPT_COLLECTION = 'reports'
RPT_ID = '_id'
USER = 'user'
CREATE_DATE = 'create_date'
EXPIRE_DATE = 'expire_date'
QRY_STR = 'qry_str'


def fetch_report(rpt_id: str):
    """
    rpt_id must be unique in our db, so we can fetch a unique
    record based on just rpt_id.
    """
    db_nm = dbc.setup_connection(dbc.USER_DB)
    return dbc.fetch_by_id(db_nm, RPT_COLLECTION, rpt_id)


def rpt_exists(rpt_id: str):
    """
    Is this email already in the user DB?
    Returns True is so, else False.
    """
    return fetch_report(rpt_id) is not None


def is_rpt_valid(rpt_id: str):
    # In the future, maybe we handle this differently.
    return rpt_exists(rpt_id)
