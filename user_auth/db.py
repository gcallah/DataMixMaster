from sqlalchemy import create_engine
from user_auth.models import Base
from user_auth.settings import DB_URI, DB_ECHO

engine = create_engine(
    DB_URI,
    echo=DB_ECHO,
    future=True
)

engine.connect()
Base.metadata.create_all(engine)
