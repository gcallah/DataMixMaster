import pytest

import data.db_connect as dbc
import data.rpt_dest as rd


TEST_NM = 'TestDest'
TEST_USER = 'test@test.com'

# We can do this globally here because it's not running on the server.
db_nm = dbc.setup_connection(dbc.API_DB)



def test_create_rpt_dest():
    ret = rd.create_rpt_dest(TEST_NM, TEST_USER)
    assert ret is not None
    dbc.del_one(db_nm, rd.RPT_DEST_COLLECT,
                filters={rd.DEST_NM: TEST_NM, rd.AUTH_USER: TEST_USER})
