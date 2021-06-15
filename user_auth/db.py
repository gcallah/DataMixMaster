import os

from sqlalchemy import create_engine

from user_auth.models import Base

DB_FILE = os.getenv('USER_DB_FILE', ':memory:')
DB_ECHO = os.getenv('USER_DB_ECHO', default='true').lower() == 'true'

engine = create_engine(
    f'sqlite:///{DB_FILE}',
    echo=DB_ECHO,
    future=True
)

engine.connect()
Base.metadata.create_all(engine)
