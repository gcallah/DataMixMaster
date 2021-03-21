# Copyright © 2020 API MixMaster LLC. All rights reserved.

"""
This file contains the tests for our app's endpoints.
"""
from source.client import get_page, PAGES


def test_pages():
    """
    Test that each path is directed to the right page information.
    """
    for path in PAGES:
        assert get_page(path) == PAGES[path]
