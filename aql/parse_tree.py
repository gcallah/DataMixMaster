"""
This module will create an executable AQL parse tree.
"""
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.before_queries as bqry

ADDED = 0
NOT_ADDED = -1

SAMPLE_COMP = apj.Title

# PROG_EXEC_ORDER = [CONSTS, BEFORE_QUERIES, QUERIES, JOIN, POST_JOIN]
EMPTY_PROG_CREATORS = {
    bqry.BEFORE_QUERIES: bqry.create_empty_before_queries,
    apj.POST_JOIN: apj.create_empty_post_join,
}

COMP_TO_SECTION_MAP = {
    apj.TITLE: {'section': apj.POST_JOIN, 'class': apj.Title}
}


def create_tree():
    """
    Creates a parse tree with empty PROG EXEC components.
    """
    empty_sections = {}
    for section in EMPTY_PROG_CREATORS:
        empty_sections[section] = EMPTY_PROG_CREATORS[section]()
    return aqlp.AQLProg(empty_sections)


def add_comp(tree: aqlp.AQLProg, comp_nm: str, comp_val):
    if comp_nm not in COMP_TO_SECTION_MAP:
        return NOT_ADDED


def print_tree(tree: aqlp.AQLProg):
    """
    We probably are going to want to fancy this up!
    """
    print(tree)


def main():
    tree = create_tree()
    add_comp(tree, SAMPLE_COMP)
    print_tree(tree)
