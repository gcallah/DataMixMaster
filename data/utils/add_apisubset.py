"""
Add a value to the APIsubset dict for an API document.
"""

import backendcore.data.db_connect as dbc
from data.apis import API_COLLECT


client = dbc.connectDB()

db_nm = dbc.get_db_variant(dbc.API_DB)

dbc.add_fld_to_all(db_nm, API_COLLECT,
                   'APIsubset.Test',
                   1)
