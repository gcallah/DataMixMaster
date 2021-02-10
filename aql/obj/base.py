# Copyright © 2021 API MixMaster LLC. All rights reserved.

from typing import List

"""
File holds generic AQL objects.
"""

TAB_STOP = 4


class AQLObject:
    """
    A simple AQLObject with no parts.
    """
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return str(self.name)

    def __eq__(self, other):
        return self.name == other.name

    def _indent_print(self, indent):
        spaces = " "*indent
        print(spaces, str(self))

    def pretty_print(self, indent=0):
        self._indent_print(indent)

    def exec(self, **kwargs):
        return self.name


class AQLDict(AQLObject):
    """
    An dict AQLObject. Each value executes independently of the rest.
    """
    def __init__(self, name, dct):
        super().__init__(name)
        self.dct = dct

    def __eq__(self, other):
        ret = super().__eq__(other)
        ret = ret and set(self.dct) == set(other.dct)
        for k in self.dct:
            ret = ret and self.dct[k] == other.dct[k]
        return ret

    def exec(self, **kwargs) -> dict:
        print("Exec'ing ", self.name)
        ret = dict()
        for key in self.dct:
            ret[key] = self.dct[key].exec(**kwargs)
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for comp in self.dct.values():
            comp.pretty_print(indent)


class OrderedAQLDict(AQLDict):
    """
    A dict AQLObject. Each value in the dict executes in a specific order. The
    return of each execution is used in the input for the next executable in
    the dict.
    """
    def __init__(self, name, dct, order):
        super().__init__(name, dct)
        self.dct = dct
        self.order = [k for k in order if k in dct]

    def exec(self, **kwargs):
        keys = [k for k in self.order if k in self.dct]
        print(f"Exec'ing {self.name} in this order: {keys}")
        ret = kwargs.copy()
        for key in keys:
            ret[key] = self.dct[key].exec(**ret)
        return ret


class AQLList(AQLObject):
    """
    A List of AQL Objects.
    """
    def __init__(self, name: str, lst: List[AQLObject]):
        super().__init__(name)
        self.lst = lst

    def __eq__(self, other):
        ret = super().__eq__(other)
        ret = ret and set(self.lst) == set(other.lst)
        return ret

    def exec(self, **kwargs) -> list:
        """
        Executes each element of the list independently of the others. Returns
        list of results.
        """
        print("Exec'ing ", self.name)
        ret = []
        for elm in self.lst:
            ret.append(elm.exec(**kwargs))
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for elm in self.lst:
            elm.pretty_print(indent)
