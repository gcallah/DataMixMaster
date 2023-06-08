import api_server.utils as utl


def test_split_list():
    lst = utl.split_list({'test': '1,2,3'}, 'test')
    assert isinstance(lst, list)
    assert '1' in lst
    assert '2' in lst
    assert '3' in lst
