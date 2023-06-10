from flask import Request

import api_server.utils as utl


def test_split_list():
    lst = utl.split_list({'test': '1,2,3'}, 'test')
    assert isinstance(lst, list)
    assert '1' in lst
    assert '2' in lst
    assert '3' in lst


def test_get_req_headers():
    """
    Tests if get_req_headers returns a dictionary of header values
    """
    request = Request({})
    test_headers = {'test1': 'test1', 'test2': 'test2'}
    request.headers = test_headers
    assert utl.get_req_headers(request) == test_headers
