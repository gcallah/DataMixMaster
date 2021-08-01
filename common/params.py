# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains all knowledge about outside params (or props)
we need in our programs.
Currently we use the prop_args pypi package to manage these.
But the main developer of that package is pretty unreliable, so
we have no idea if he will continue to maintain it.
Wrap it all here!
"""

import propargs.propargs as pa

API_ID = 'api_id'
API_IDS = 'api_ids'


def get_prop(prop_nm, default=None):
    return pa.get_prop(prop_nm, default_val=default)
