# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Initializes the DB engine. Provides DB helper methods & classes.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from user_auth.settings import DB_URI, DB_ECHO

engine = create_engine(
    DB_URI,
    echo=DB_ECHO,
    future=True
)

Session = sessionmaker(bind=engine)
