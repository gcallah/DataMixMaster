"""
Contains helpful functions for dealing with environment variables.
"""

import os

import common.str_utils as stru

FLAG_OFF_BIT = "0"
FLAG_ON_BIT = "1"


def flag_on(var_nm: str):
    """
    Determines whether a env flag is "on".

    Rules:
    Return False if
        - the var with the given name is not in the env
        - the var's value is "0"
    Return True if
        - the env var's value is "1"
        - the env var's value is "True" (any case)

    TODO: If the var does not fit any of these criteria,
    what should happen? Return False, raise error, or return
    error code?
    """
    val = os.getenv(var_nm)
    if val is None:
        return False
    if val == FLAG_OFF_BIT:
        return False
    if val == FLAG_ON_BIT:
        return True
    return stru.is_true(val)
