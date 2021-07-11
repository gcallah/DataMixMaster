# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Module for logging.
"""

INFO = "INFO"
WARN = "WARN"
ERROR = "ERROR"


def _log_action(msg):
    """
    Message is already formatted.
    """
    print(msg)
    return msg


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
