import os
from datetime import timedelta

AUTH_KEY_TTL = timedelta(minutes=int(os.getenv('AUTH_KEY_TTL', 1440)))
PW_RESET_TOK_TTL = timedelta(minutes=int(os.getenv('PW_RESET_TOK_TTL', 15)))
