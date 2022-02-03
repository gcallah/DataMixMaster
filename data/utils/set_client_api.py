"""
Turn APIs on or off for some client.
"""
import sys
import pymongo as pym

import db_connect as dbc
from apis import API_COLLECT

API_ID = 1
CLIENT_NAME = 2
ON_OR_OFF = 3

ON = 1
OFF = 0

client = dbc.connectDB()

db_nm = dbc.get_db_variant(dbc.API_DB)


def set_access(api_id, client_name, state):
    """
    Reset access for some client for some API ID.
    """
    pass


def main():
    """
    Reset access for some API for some client.
    """
    if len(sys.argv) < 4:
        print(f"Usage: {sys.argv[0]} API_ID client_name on_or_off")
        exit(1)
    set_access(sys.argv[API_ID], sys.argv[CLIENT_NAME], sys.argv[ON_OR_OFF])
    exit(0)


if __name__ == '__main__':
    main()
