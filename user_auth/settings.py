import os

DB_FILE = os.getenv('USER_DB_FILE', ':memory:')
DB_ECHO = os.getenv('USER_DB_ECHO', default='true').lower() == 'true'
DB_URI = f'sqlite:///{DB_FILE}'
