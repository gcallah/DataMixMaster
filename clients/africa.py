# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module deals with code specific to the web site of our Africa pages.
"""
from pathlib import Path

AFRICA_DIR = 'africa'
AFRICA_PATH = 'clients/africa'
DEF_PAGE = 'index.html'


def get_page(topdir, path=DEF_PAGE):
    """
    Retrieve a page for the SFA web site.
    """
    return Path(topdir) / AFRICA_PATH / path
