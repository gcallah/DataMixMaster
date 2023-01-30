# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains knowledge about outside params (or props)
we need in our programs.
Currently we use the prop_args pypi package to manage these.
But the main developer of that package is VERY unreliable,
and liable to fits of madness, so let's not count on it elsewhere:
Wrap all calls to it here!
"""

import propargs.propargs as pa

API_ID = 'api_id'
API_IDS = 'api_ids'
START_DATE = 'start_date'
END_DATE = 'end_date'
# we will use our daily silver prices collections for a "always"
# available data source
KOUKOU_API = 'CSVURL1576134195'

STD_DATE_FORMAT = '%Y/%m/%d'


def create_props(name, contents=None):
    return pa.PropArgs.create_props('props', prop_dict=contents)


def get_prop(prop_nm, default=None):
    return pa.get_prop(prop_nm, default_val=default)


def to_dict(props):
    """
    Return properties as dict.
    """
    return {k: props.get(k) for k in props}


def dict2params(dct):
    """
    Convert an "ordinary" dict into one suitable for initing
    props.
    """
    return {k: dict(val=val) for k, val in dct.items()}
