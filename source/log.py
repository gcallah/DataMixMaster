# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
Module for logging.
"""


def log_info(msg):
    """
    Prints info-level log to stdout.
    """
    print(f'INFO: {msg}')


def log_warn(msg):
    """
    Prints warn-level log to stdout.
    """
    print(f'WARN: {msg}')


def log_error(msg):
    """
    Prints error-level log to stdout.
    """
    print(f'ERROR: {msg}')
