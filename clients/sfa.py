# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module deals with code specific to the web site of our client SFA.
"""
from pathlib import Path

SFA_DIR = 'sfa'
DEF_PAGE = 'index.html'


def get_page(topdir, subdir=None, page=DEF_PAGE):
    """
    Retrieve a page for the SFA web site.
    """
    if subdir is not None:
        sfa_page = Path(topdir) / SFA_DIR / subdir / page
    else:
        sfa_page = Path(topdir) / SFA_DIR / page
    return sfa_page
