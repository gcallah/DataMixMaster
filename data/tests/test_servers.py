
"""
This is the test module for our servers module.
"""

import data.servers as svr


def test_get_valid_servers():
    assert isinstance(svr.get_valid_servers(), list)


def test_is_valid_server():
    for server in svr.get_valid_servers():
        assert svr.is_valid_server(server)


def test_get_servers_map():
    assert isinstance(svr.get_servers_map(), dict)
