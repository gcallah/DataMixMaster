# Copyright © 2021 API MixMaster LLC. All rights reserved.
"""
File contains functional programming auxiliary methods.
"""

from functools import reduce
from typing import Callable, List


def compose(fs: List[Callable]):
    """
    Compose list of functions. Leftmost applies first.
    """
    def comp2(f, g):
        return lambda x: g(f(x))
    return reduce(comp2, fs, lambda x: x)
