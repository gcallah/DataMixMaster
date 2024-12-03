
"""
Provides some project-wide constants.
"""
from backendcore.common.constants import (  # noqa 401
    AUTH_KEY,
    CODE,
    CREATE_DATE,
    EMAIL,
    NAME,
    OBJ_ID_NM,
    PASS_PHRASE,
    STD_DATE_FORMAT,
)

from backendcore.data.db_connect import get_db_id_len

SUCCESS = 0
ERROR = -1

DB_ID_LEN = get_db_id_len()

END_DATE = 'end_date'
START_DATE = 'start_date'

SORT = 'sort'

FREQ = 'freq'
