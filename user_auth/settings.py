import os
from datetime import timedelta

USE_MONGO = os.getenv('USE_MONGO', False)
DB_FILE = os.getenv('USER_DB_FILE', ':memory:')
DB_ECHO = os.getenv('USER_DB_ECHO', default='false').lower() == 'true'
DB_URI = f'sqlite:///{DB_FILE}'
AUTH_KEY_TTL = timedelta(minutes=int(os.getenv('AUTH_KEY_TTL', 1440)))
PW_RESET_TOK_TTL = timedelta(minutes=int(os.getenv('PW_RESET_TOK_TTL', 15)))
