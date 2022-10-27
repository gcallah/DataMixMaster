# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Module for logging.
"""

import os
import sys

from datetime import datetime as dt
from datetime import timezone as tz


DEBUG = "DEBUG"
INFO = "INFO"
WARN = "WARN"
ERROR = "ERROR"

DEBUG_ON = os.getenv(DEBUG, False)
log_dest = sys.stderr if os.getenv("LOG_TO_STDERR", False) else sys.stdout

# Some of our servers (PythonAnywhere) may prepend their own data to our
# logs (like a timestamp). We'll use a prefix to disambiguated our logs
# from their addition.
LOG_PREF = '|'


def _log_action(msg):
    """
    Message is already formatted.
    """
    print(
        f'{LOG_PREF} {dt.now(tz.utc).isoformat()} {msg}',
        file=log_dest
    )
    return msg


def log_debug(msg):
    """
    Does logging only when DEBUG flag is on.
    """
    if DEBUG_ON:
        return _log_action(f'{DEBUG}: {msg}')
    else:
        return msg  # can be used for testing


def log_info(msg):
    """
    Does info-level logging.
    """
    return _log_action(f'{INFO}: {msg}')


def log_warn(msg):
    """
    Does warning level logging.
    """
    return _log_action(f'{WARN}: {msg}')


def log_error(msg):
    """
    Does error-level logging.
    """
    return _log_action(f'{ERROR}: {msg}')
