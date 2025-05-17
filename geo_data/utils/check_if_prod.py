import os

import backendcore.data.db_connect as dbc


def check_db():
    local_db = os.environ.get("LOCAL_MONGO", dbc.LOCAL)
    if local_db != dbc.LOCAL:
        proceed = input('You are running against the cloud db; continue (y/n)? ')
        if proceed != 'y':
            exit(1)
    else:
        print('You are running against local db, good!')
        
