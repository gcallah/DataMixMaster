# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Initializes the DB engine. Provides DB helper methods.
"""

from sqlalchemy import create_engine
from user_auth.settings import DB_URI, DB_ECHO

engine = create_engine(
    DB_URI,
    echo=DB_ECHO,
    future=True
)
