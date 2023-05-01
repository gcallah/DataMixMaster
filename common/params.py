# Copyright 2020 API MixMaster LLC. All rights reserved.
"""
This module contains knowledge about outside params (or props)
we need in our programs.
Currently we use the prop_args pypi package to manage these.
Wrap all calls to it here!
"""

import propargs.propargs as pa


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
