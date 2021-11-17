# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module deals with code specific to the web site of our Africa pages.
"""
import os
from pathlib import Path

DASHBOARDS_HOME = 'dashboards'
WHICH_DASH = os.environ.get('WHICH_DASH', 'africa')
DASH_DIR = f'{DASHBOARDS_HOME}/{WHICH_DASH}'
DEF_PAGE = 'index.html'


def get_page(path=DEF_PAGE):
    """
    Retrieve a page for the SFA web site.
    """
    return Path(DASH_DIR) / path
