# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Module for logging.
"""

import os

LOG_LEN = 'LOG_LEN'
_MAX_LEN = int(os.getenv(LOG_LEN, 0))  # 0 means "no maximum log length"


def log_info(msg):
    """
    Prints info-level log to stdout.
    """
    _chunk_print(f'INFO: {msg}')


def log_warn(msg):
    """
    Prints warn-level log to stdout.
    """
    _chunk_print(f'WARN: {msg}')


def log_error(msg):
    """
    Prints error-level log to stdout.
    """
    _chunk_print(f'ERROR: {msg}')


def _chunk_print(msg):
    """
    Print in chunks.
    """
    if max_len := _get_max_len():
        for i in range(0, len(msg), max_len):
            print(msg[i:i + max_len])
    else:
        print(msg)


def _get_max_len():
    """
    We wrap the _MAX_LEN constant in a getter for unit testing purposes.
    """
    return _MAX_LEN
