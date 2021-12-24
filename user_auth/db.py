# Copyright 2021 API MixMaster LLC. All rights reserved.
"""
Initializes the DB engine. Provides DB helper methods & classes.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from user_auth.settings import DB_URI, DB_ECHO, USE_MONGO

if not USE_MONGO:
    # if we're using Mongo, let's not connect!
    engine = create_engine(
        DB_URI,
        echo=DB_ECHO,
        future=True
    )

    Session = sessionmaker(bind=engine)
