# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
Module for parsing the consts section of an AQL query.
"""

from aql.obj.base import AQLObject, AQLDict
from aql.constants import CONSTS


def parse_consts(section: None) -> AQLDict:
    """
    The consts section merely defines the NO_CHANGE const. So the section
    is merely a null value.
    """
    return AQLDict(CONSTS, {CONSTS: AQLObject(section)})
