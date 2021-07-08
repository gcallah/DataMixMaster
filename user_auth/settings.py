import os
from datetime import timedelta

DB_FILE = os.getenv('USER_DB_FILE', ':memory:')
DB_ECHO = os.getenv('USER_DB_ECHO', default='true').lower() == 'true'
DB_URI = f'sqlite:///{DB_FILE}'
print(f'{DB_URI=}')
AUTH_KEY_TTL = timedelta(minutes=int(os.getenv('AUTH_KEY_TTL', 1440)))
