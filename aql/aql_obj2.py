#!/usr/bin/env python3

"""
The AQL target language.
"""
from typing import List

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

    def exec(self):
        print("Exec'ing ", self.name)


class AQLDict(AQLObject):
    """
    An AQLObject dat got parts.
    """
    def __init__(self, name, dct, order=None):
        super().__init__(name)
        self.components = dct
        self.order = order

    def exec(self):
        key_list = list(self.components.keys())
        if self.order is not None:
            key_list = self.order
        for key in key_list:
            self.components[key].exec()

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for comp in self.components.values():
            comp.pretty_print(indent)


class AQLList(AQLObject):
    """
    A List of AQL Objects.
    """

    def __init__(self, name: str, lst: List[AQLObject]):
        super().__init__(name)
        self.lst = lst

    def exec(self):
        for elm in self.lst:
            elm.exec()

    def pretty_print(self, indent=0):
        self._indent_print(indent)
        indent += TAB_STOP
        for elm in self.lst:
            elm.pretty_print(indent)


def main():
    inner_dict = {}
    for i in range(0, 10):
        inner_dict[i] = AQLObject(str(i))
    inner_list = []
    for i in range(0, 10):
        inner_list.append(AQLObject(str(i)))
    outer_dict = {
        "out1": AQLDict("Out 1", inner_dict),
        "out2": AQLDict("Out 2", inner_dict),
        "out3": AQLList("Out 3", inner_list)
    }
    prog = AQLDict("The program", outer_dict)
    prog.pretty_print()


if __name__ == "__main__":
    main()
