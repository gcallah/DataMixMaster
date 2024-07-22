import os
from datetime import timedelta

import backendcore.common.time_fmts as tfmt

# Giving the user lots of time until we sort out what TZ we are in!
AUTH_KEY_TTL = timedelta(minutes=int(os.getenv('AUTH_KEY_TTL',
                                               tfmt.MINS_PER_DAY)))
PW_RESET_TOK_TTL = timedelta(minutes=int(os.getenv('PW_RESET_TOK_TTL',
                                                   tfmt.MINS_PER_DAY)))
