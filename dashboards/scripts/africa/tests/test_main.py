import dashboards.scripts.africa.main as am

def test_lib_list():
    """
    Tests that every element of the library is a Page.
    """
    assert len(am.LIB) > 0
    for page in am.LIB:
        assert isinstance(page, am.Page)
