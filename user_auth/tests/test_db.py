from sqlalchemy import text

from user_auth.db import engine


def test_connection():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 'hello world'"))
        assert result.all() == [('hello world',)]
