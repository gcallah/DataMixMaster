"""
This module will create an executable AQL parse tree.
"""
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.before_queries as bqry

ADDED = 0
NOT_ADDED = -1

SAMPLE_COMP = apj.Title
SAMPLE_NAME = apj.TITLE

# PROG_EXEC_ORDER = [CONSTS, BEFORE_QUERIES, QUERIES, JOIN, POST_JOIN]
EMPTY_PROG_CREATORS = {
    bqry.BEFORE_QUERIES: bqry.create_empty_before_queries,
    apj.POST_JOIN: apj.create_empty_post_join,
}

SECTION = 'section'
CLASS = 'class'
COMP_TO_SECTION_MAP = {
    apj.TITLE: {SECTION: apj.POST_JOIN, CLASS: apj.Title}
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
    else:
        add_instr = COMP_TO_SECTION_MAP[comp_nm]
        section = add_instr[SECTION]
        tree[section].add_comp(comp_nm, add_instr[CLASS](comp_val))
        return ADDED


def main():
    tree = create_tree()
    add_comp(tree, SAMPLE_NAME, 'A Title')
    print(str(tree))


if __name__ == "__main__":
    main()
