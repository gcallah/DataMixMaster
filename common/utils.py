"""
Various little useful tidbits of code with no other home.
"""

import os


def get_proc_req_dir():
    return 'api_server'


def get_home_dir():
    return os.environ.get('KOUKOU_HOME', '/app')
