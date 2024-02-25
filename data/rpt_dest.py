"""
This module deals with reports that have a special destination,
such as a web page.
"""

from common.constants import (
    NAME,
)

import backendcore.data.db_connect as dbc


DEST_NM = 'dest_nm'  # for users of this module
RPT_DEST_COLLECT = 'report_destinations'
AUTH_USERS = 'auth_users'


def create_rpt_dest(dest_nm: str, auth_users):
    if isinstance(auth_users, str):
        auth_users = [auth_users]
    elif not isinstance(auth_users, list):
        raise TypeError(f'Bad auth_users type: {type(auth_users)}')
    rpt_dest = {NAME: dest_nm, AUTH_USERS: auth_users}
    db_nm = dbc.setup_connection(dbc.API_DB)
    if exists(dest_nm):
        raise ValueError(f'{dest_nm} already exists in {RPT_DEST_COLLECT}')
    return dbc.insert_doc(db_nm, RPT_DEST_COLLECT, rpt_dest)


def fetch_rpt_dests():
    db_nm = dbc.setup_connection(dbc.API_DB)
    raw_rpt_dest_list = dbc.fetch_all(db_nm, RPT_DEST_COLLECT,
                                      sort=dbc.ASC, sort_fld=NAME)
    rpt_dest_list = []
    for dest in raw_rpt_dest_list:
        rpt_dest_list.append(dest.get(NAME, ''))
    return rpt_dest_list


def fetch_rpt_dests_w_auth():
    db_nm = dbc.setup_connection(dbc.API_DB)
    raw_rpt_dest_list = dbc.fetch_all(db_nm, RPT_DEST_COLLECT,
                                      sort=dbc.ASC, sort_fld=NAME)
    rpt_dest_list = []
    for dest in raw_rpt_dest_list:
        dest_rec = {NAME: dest.get(NAME, ''),
                    AUTH_USERS: dest.get(AUTH_USERS, [])}
        rpt_dest_list.append(dest_rec)
    return rpt_dest_list


def fetch_rpt_dest(dest_nm: str):
    """
    dest_nm must be unique in our db, so we can fetch a unique
    record based on just dest_nm.
    """
    db_nm = dbc.setup_connection(dbc.API_DB)
    try:
        return dbc.fetch_one(db_nm, RPT_DEST_COLLECT, {NAME: dest_nm})
    except Exception as err:
        print(err)
    return None


def exists(dest_nm: str):
    """
    Does the report destination exist?
    Don't need db connect, since the fetch does that for us.
    """
    return fetch_rpt_dest(dest_nm) is not None


def is_valid_user(dest_nm: str, user: str):
    rpt_dest = fetch_rpt_dest(dest_nm)
    return user in rpt_dest[AUTH_USERS]


def main():
    print(fetch_rpt_dests_w_auth())


if __name__ == "__main__":
    main()
