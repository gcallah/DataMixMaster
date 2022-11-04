# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
This module deals with code specific to the web site of our Africa pages.
"""
import os

KOUKOU_HOME = os.getenv('KOUKOU_HOME')

DASHBOARDS_HOME = 'dashboards'
WHICH_DASH = os.environ.get('WHICH_DASH', 'sfa')
DASH_DIR = f'{DASHBOARDS_HOME}/{WHICH_DASH}'
STATIC_DIR = f'{KOUKOU_HOME}/{DASH_DIR}/static'
DEF_PAGE = 'index.html'


def get_path(topdir, path=DEF_PAGE):
    """
    Retrieve the path to a dashboard web site.
    """
    return f'{topdir}/{DASH_DIR}/{path}'
