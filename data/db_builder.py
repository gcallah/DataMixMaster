# Copyright © 2021 API MixMaster LLC. All rights reserved.

import os
import secrets
import string
import sqlite3
import uuid
from datetime import datetime
from datetime import timedelta
from hashlib import sha256


path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
DB_FILE = os.path.join(path, "database.db")
UUID_TIME = 6
TIME_TO_LIVE = timedelta(days=30)


def create_db():
    """
    Initializes tables in database
    """

    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        email TEXT,
        first_name TEXT,
        last_name TEXT,
        password TEXT,
        salt TEXT,
        key TEXT,
        issue_time TEXT,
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
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    result = c.execute("""
    SELECT email
    FROM users
    WHERE email = '{}'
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
            '{}',
            '{}',
            '{}',
            '{}',
            '{}',
            '{}',
            '{}'
            )
        """.format(email, first_name, last_name, hash, salt, "", ""))
        db.commit()
        db.close()
        return True
    db.close()
    return False


def authenticate_user(email, password):
    """
    Attempts to authenticate a email password pair

    Returns:
        True on successful auth
        False on unsuccessful auth
    """
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    result = c.execute("""
    SELECT salt, password
    FROM users
    WHERE email='{}'
    """.format(email)).fetchone()
    if result is not None:
        salt = result[0]
        actual_password = result[1]

        salted_password = password + salt
        entered_password = sha256(salted_password.encode('utf-8')).hexdigest()

        return actual_password == entered_password
    return False


def auth_key(key):
    """
    Check if an API key exists

    Returns:
        True on success
        False otherwise
    """
    print("auth key: " + key)
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    result = c.execute("""
    SELECT email, issue_time
    FROM users
    WHERE key='{}'
    """.format(key)).fetchone()

    if result is not None:
        # TODO
        # use email to track last visit and frequency of visits
        # email = result[0]
        time = datetime.fromisoformat(result[1])
        print("time: " + time)
        print("time passed: " + (datetime.now() - time))
        if datetime.now() - time < TIME_TO_LIVE:
            return True
    print("???")
    return False


def generate_new_key(email, password):
    """
    Generates a new API key for a user

    Returns:
        str new key on success
        None otherwise
    """
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    if authenticate_user(email, password):
        new_uuid = uuid.uuid4()
        key = str(new_uuid)
        time = datetime.now().isoformat()
        print(key)
        print(time)
        print(email)
        c.execute("""
        UPDATE users
        SET key='{}', issue_time='{}'
        WHERE email='{}'
        """.format(key, time, email))

        print("gen key:  " + key)
        return key
    return None


def remove_user(email, password):
    """
    Attempts to remove a user from the user table

    Returns:
        True on successful removal
        False otherwise
    """
    db = sqlite3.connect(DB_FILE)
    c = db.cursor()

    result = c.execute("""
    SELECT salt, password
    FROM users
    WHERE email='{}'
    """.format(email)).fetchone()
    if result is not None:
        salt = result[0]
        actual_password = result[1]

        salted_password = password + salt
        entered_password = sha256(salted_password.encode('utf-8')).hexdigest()
        if actual_password == entered_password:
            c.execute("""
            DELETE FROM users WHERE email='{}'
            """.format(email))

            db.commit()
            db.close()
            return True
    db.close()
    return False
