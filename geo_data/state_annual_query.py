"""
This is our interface to our state data.
We never expect our users to add or delete state,
so we make no provisions for that.
"""
from copy import deepcopy  # noqa F401

import data.db_connect as dbc
import data.query as qry  # noqa F401

from geo_data.state_fields import (  # noqa F401
    STATE_CODE,
    STATE_NM,
)

SUCCESS = 0
STATE_DOESNT_EXIST = -2

STATE_DB = dbc.GEO_DB
STATE_ANN_COLLECT = 'USStatesYearly'

state_list = None
state_dict = None
choices = None


def fetch_list():
    pass


def fetch_dict():
    pass


def main():
    """
    Run this as a program to see the output formats!
    """
    pass


if __name__ == '__main__':
    main()
