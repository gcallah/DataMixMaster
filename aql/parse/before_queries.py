# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing the before-queries section of an AQL query.
"""

from typing import Union

from aql.obj.base import AQLObject, AQLDict
from aql.constants import BEFORE_QUERIES, FREQ, ORIGIN, START
from exceptions.exceptions import BadQueryError


def parse_freq(feature: str) -> AQLObject:
    """
    The frequency is a string.
    """
    return AQLObject(feature)


def parse_origin(feature: str) -> AQLObject:
    """
    The origin is a string.
    """
    return AQLObject(feature)


def parse_start(feature: str) -> AQLObject:
    """
    The start is a string.
    """
    return AQLObject(feature)


FEATURES = {
    FREQ: parse_freq,
    ORIGIN: parse_origin,
    START: parse_start
}


def parse_feature(name: str, feature: Union[str, dict]) -> AQLObject:
    """
    A feature is a string name and its associated value.
    """
    print("In parse_feature")
    if name not in FEATURES:
        raise BadQueryError(f"Unknown feature name: {name}")
    return FEATURES[name](feature)


def parse_before_queries(section: dict) -> AQLDict:
    """
    The before-queries section consists of either
        (1) None
        or
        (2) One or more of:
            FeatureName: FeatureBody
    """
    print("In parse_before_queries")
    if not section:
        return AQLDict(BEFORE_QUERIES, {BEFORE_QUERIES: None})
    dct = dict()
    for nm, feature in section.items():
        dct[nm] = parse_feature(nm, feature)
    return AQLDict(BEFORE_QUERIES, dct)
