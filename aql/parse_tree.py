"""
This module will create an executable AQL parse tree.
"""
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.before_queries as bqry

# PROG_EXEC_ORDER = [CONSTS, BEFORE_QUERIES, QUERIES, JOIN, POST_JOIN]
EMPTY_PROG_CREATORS = {
    bqry.BEFORE_QUERIES: bqry.create_empty_before_queries,
    apj.POST_JOIN: apj.create_empty_post_join,
}


def create_tree():
    """
    Creates a parse tree with empty PROG EXEC components.
    """
    empty_sections = {}
    for section in EMPTY_PROG_CREATORS:
        empty_sections[section] = EMPTY_PROG_CREATORS[section]()
    return aqlp.AQLProg(empty_sections)


def add_comp(tree: aqlp.AQLProg):
    pass
