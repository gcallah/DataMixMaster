"""
Add a value to the APIsubset dict for an API document.
"""

import db_connect as dbc
from apis import API_COLLECT


client = dbc.connectDB()
print(client)

db_nm = get_db_variant(dbc.API_DB)

                'KouKou': 1, 'SFA': 1, 'Africa': 1}


