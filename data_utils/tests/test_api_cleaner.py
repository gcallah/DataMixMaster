import data_utils.api_cleaner as aclnr


def test_fetch_data():
    assert isinstance(aclnr.fetch_data(), list)


def test_clean_data():
    """
    This is a pipeline function that should operate on the output
    of fetch_data().
    """
    assert isinstance(aclnr.clean_data(aclnr.fetch_data()), list)
