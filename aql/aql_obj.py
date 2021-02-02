#!/usr/bin/env python3

# Copyright © 2021 API MixMaster LLC. All rights reserved.

"""
The AQL target language.
"""
import sys
from typing import List

from source.data_set import DataSet

TAB_STOP = 4


class AQLObject:
    """
    A simple AQLObject with no parts.
    """
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return str(self.name)

    def _indent_print(self, indent):
        spaces = " "*indent
        print(spaces, str(self))

    def pretty_print(self, indent=0):
        self._indent_print(indent)

    def exec(self, **kwargs):
        return self.name


class AQLDict(AQLObject):
    """
    An dict AQLObject.
    """
    def __init__(self, name, dct, order=None):
        super().__init__(name)
        self.dct = dct
        self.order = order

    def exec(self, **kwargs) -> dict:
        print("Exec'ing ", self.name)
        keys = self.order or list(self.dct)
        ret = kwargs.copy()
        for key in keys:
            ret[key] = self.dct[key].exec(**ret)
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for comp in self.dct.values():
            comp.pretty_print(indent)


class AQLList(AQLObject):
    """
    A List of AQL Objects.
    """

    def __init__(self, name: str, lst: List[AQLObject]):
        super().__init__(name)
        self.lst = lst

    def exec(self) -> list:
        print("Exec'ing ", self.name)
        ret = []
        for elm in self.lst:
            ret.append(elm.exec())
        return ret

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for elm in self.lst:
            elm.pretty_print(indent)


class AQLSourceID(AQLObject):

    def exec(self) -> DataSet:
        print("Exec'ing ", self.name)
        return DataSet.from_api_call(self.name)


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} [yaml_file]")
        return
    yaml_file = open(sys.argv[1], "r")
    yaml_text = yaml_file.read()
    from aql.parse import parse_aql
    aql = parse_aql(yaml_text)
    aql.exec()


if __name__ == "__main__":
    main()
