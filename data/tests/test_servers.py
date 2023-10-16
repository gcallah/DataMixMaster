
"""
This is the test module for our servers module.
"""

import common.custom_validators as vld

import data.servers as svr


def test_get_valid_servers():
    assert isinstance(svr.get_valid_servers(), list)


def test_is_valid_server():
    for server in svr.get_valid_servers():
        assert svr.is_valid_server(server)


def test_get_servers_map():
    assert isinstance(svr.get_servers_map(), dict)


def test_get_url():
    for server in svr.get_valid_servers():
        url = svr.get_url(server)
        assert vld.is_valid_url(url)
