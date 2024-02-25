"""
Turn APIs on or off for some client.
"""
import sys

import backendcore.data.db_connect as dbc
import api_data.api_query as aqry

API_ID_POS = 1
CLIENT_NM_POS = 2
ON_OR_OFF_POS = 3

ON = 1
OFF = 0

client = dbc.connectDB()

db_nm = dbc.get_db_variant(dbc.API_DB)


def set_access(api_id, client_nm, state):
    """
    Reset access for some client for some API ID.
    """
    return dbc.update_fld(db_nm, aqry.API_COLLECT,
                          {aqry.API_ID: api_id},
                          f'{aqry.API_SUBSET}.{client_nm}', state)


def main():
    """
    Reset access for some API for some client.
    """
    if len(sys.argv) < 4:
        print(f"Usage: {sys.argv[0]} API_ID client_name on_or_off")
        exit(1)
    set_access(sys.argv[API_ID_POS], sys.argv[CLIENT_NM_POS],
               sys.argv[ON_OR_OFF_POS])
    exit(0)


if __name__ == '__main__':
    main()
