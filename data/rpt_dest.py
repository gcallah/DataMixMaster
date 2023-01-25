"""
This module deals with reports that have a special destination,
such as a web page.
"""

import data.db_connect as dbc


RPT_DEST_COLLECT = 'report_destinations'
DEST_NM = 'dest_nm'
AUTH_USER = 'auth_user'


def create_rpt_dest(dest_nm: str, auth_user: str):
    rpt_dest = {DEST_NM: dest_nm, AUTH_USER: auth_user}
    db_nm = dbc.setup_connection(dbc.API_DB)
    return dbc.insert_doc(db_nm, RPT_DEST_COLLECT, rpt_dest)


def fetch_rpt_dest(dest_nm: str):
    """
    dest_nm must be unique in our db, so we can fetch a unique
    record based on just dest_nm.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    try:
        return dbc.fetch_one(db_nm, RPT_DEST_COLLECT, {DEST_NM: dest_nm})
    except Exception as err:
        print(err)
        return None
