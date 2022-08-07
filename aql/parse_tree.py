"""
This module will create an executable AQL parse tree.
"""
import aql.aql_prog as aqlp


def create_tree():
    """
    Creates an empty parse tree.
    """
    return aqlp.AQLProg({})


def add_comp(tree: aqlp.AQLProg):
    pass
