"""
Rename the API "cat" field to "cat_code".
"""

import backendcore.data.db_connect as dbc

from apis import API_COLLECT


client = dbc.connectDB()

db_nm = dbc.get_db_variant(dbc.API_DB)

dbc.rename(db_nm, API_COLLECT,
           {'cat': 'cat_code'})
