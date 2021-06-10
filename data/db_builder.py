# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
import secrets
import string
import sqlite3
from hashlib import sha256


path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
f = os.path.join(path, "database.db")


def create_db():
    """
    Initializes tables in database
    """
    print(f)

    db = sqlite3.connect(f)
    c = db.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        email TEXT,
        first_name TEXT,
        last_name TEXT,
        password TEXT,
        salt TEXT,
        PRIMARY KEY (email)
    )""")
    db.commit()
    db.close()

    return True


def add_user(email, password, first_name, last_name):
    """
    Attempts to add a user to the user table

    Returns:
        True on success
        False on failure
    """
    db = sqlite3.connect(f)
    c = db.cursor()

    result = c.execute("""
    SELECT email FROM users WHERE email = '{0}'
    """.format(email))
    # TODO
    # Check for best practice with string sanitization
    # and formatting
    if result.fetchone() is None:
        alphabet = string.ascii_letters + string.digits
        salt = ''.join(secrets.choice(alphabet) for i in range(256))

        salted_password = password + salt
        hash = sha256(salted_password.encode('utf-8')).hexdigest()

        # TODO
        # check email
        # add password length/strength restrictions

        c.execute("""
        INSERT INTO users VALUES(
            '{0}',
            '{1}',
            '{2}',
            '{3}',
            '{4}'
            )
        """.format(email, first_name, last_name, hash, salt))
        db.commit()
        db.close()
        return True
    else:
        db.close()
        return False


def authenticate_user(email, password):
    """
    Attempts to authenticate a email password pair

    Returns:
        True on successful auth
        False on unsuccessful auth
    """
    db = sqlite3.connect(f)
    c = db.cursor()

    result = c.execute("""
    SELECT salt, password FROM users WHERE email = {0}
    """.format(email)).fetchone()
    if result is not None:
        salt = result[0]
        actual_password = result[1]

        salted_password = password + salt
        entered_password = sha256(salted_password.encode('utf-8')).hexdigest()

        return actual_password == entered_password
    return False


def remove_user(email, password):
    """
    Attempts to remove a user from the user table

    Returns:
        True on successful removal
        False otherwise
    """
    db = sqlite3.connect(f)
    c = db.cursor()

    result = c.execute("""
    SELECT salt, password FROM users WHERE email='{0}'
    """.format(email)).fetchone()
    if result is not None:
        salt = result[0]
        actual_password = result[1]

        salted_password = password + salt
        entered_password = sha256(salted_password.encode('utf-8')).hexdigest()
        if actual_password == entered_password:
            c.execute("""
            DELETE FROM users WHERE email='{0}'
            """.format(email))

            db.commit()
            db.close()
            return True
    db.close()
    return False
