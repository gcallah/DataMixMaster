"""
Code relating to edit groups.
"""
from common.api_consts import NAME
import data.db_connect as dbc

EDIT_GRP_DB = dbc.USER_DB
EDIT_GRP_COLLECT = 'edit_groups'
USERS = 'users'

TEST_NAME = 'test_name'
TEST_USERS = ['someone@somewhere.org', 'someoneelse@somewhere.org']

TEST_EDIT_GROUP = {
    NAME: TEST_NAME,
    USERS: TEST_USERS,
}


def fetch_edit_group(name: str) -> dict:
    db_nm = dbc.setup_connection(EDIT_GRP_DB)
    return dbc.fetch_one(db_nm, EDIT_GRP_COLLECT,
                         filters={NAME: name})


def fetch_edit_group_users(name: str) -> list:
    edit_grp = fetch_edit_group(name)
    return edit_grp[USERS]


"""
The next two functions exist for our tests, and so need not be tested
themselves.
"""


def add_edit_grp(edit_grp_dict):
    db_nm = dbc.setup_connection(EDIT_GRP_DB)
    return dbc.insert_doc(db_nm, EDIT_GRP_COLLECT, edit_grp_dict)


def del_edit_grp(edit_grp_nm):
    db_nm = dbc.setup_connection(EDIT_GRP_DB)
    return dbc.del_one(db_nm, EDIT_GRP_COLLECT, {NAME: edit_grp_nm})


def main():
    edit_grp = fetch_edit_group('SFA')
    print(edit_grp)


if __name__ == "__main__":
    main()
