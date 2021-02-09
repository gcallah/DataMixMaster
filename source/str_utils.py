# Copyright © 2020 API MixMaster LLC. All rights reserved.
"""
Contains helpful methods on strings.
"""
from typing import Optional


def is_true(s: Optional[str]) -> bool:
    """
    Returns True if the input can be lower-cased as "true".

    Parameters
    ----------
    s : str

    Returns
    -------
    bool
    """
    if not s:
        return False

    return s.lower() == 'true'
