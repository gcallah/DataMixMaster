import json
import pathlib
import os

DATA_DIR_PATH = pathlib.Path(os.getenv('DATA_DIR', '.'))
EMAIL_NOTIFY_DB_PATH = DATA_DIR_PATH / 'email_notify.json'
READ_ONLY = 'r'


def get_user_info_recipients():
    with open(EMAIL_NOTIFY_DB_PATH, READ_ONLY) as fh:
        recips = json.load(fh)
    return recips
