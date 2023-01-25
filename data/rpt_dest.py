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
