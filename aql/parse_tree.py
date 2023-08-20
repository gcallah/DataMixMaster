"""
This module will create an executable AQL parse tree.
"""
import aql.aql_entities as aent
import aql.aql_prog as aqlp
import aql.aql_post_join as apj
import aql.aql_query as aqry
import aql.before_queries as bqry

ADDED = 0
NOT_ADDED = -1

SAMPLE_COMP = apj.Title
SAMPLE_NAME = apj.TITLE

EMPTY_PROG_CREATORS = {
    aqry.QUERIES: aqry.create_empty_queries,
    apj.POST_JOIN: apj.create_empty_post_join,
    bqry.BEFORE_QUERIES: bqry.create_empty_before_queries,
}

SECTION = 'section'
CREATOR = 'creator'
ORIGIN = bqry.ORIGIN
FREQ = bqry.FREQ
ID = aqry.ID
MISSING_DATA = apj.MISSING_DATA
DEF_MD = apj.DEF_MD
TITLE = apj.TITLE
SORT = apj.SORT
DEF_SORT = apj.DESC

COMP_TO_SECTION_MAP = {
    ORIGIN: {
        SECTION: bqry.BEFORE_QUERIES,
        CREATOR: bqry.Origin
    },
    FREQ: {
        SECTION: bqry.BEFORE_QUERIES,
        CREATOR: bqry.Freq
    },
    ID: {
        SECTION: aqry.QUERIES,
        CREATOR: aqry.create_query_from_id
    },
    MISSING_DATA: {
        SECTION: apj.POST_JOIN,
        CREATOR: apj.MissingData
    },
    TITLE: {
        SECTION: apj.POST_JOIN,
        CREATOR: apj.Title
    },
    SORT: {
        SECTION: apj.POST_JOIN,
        CREATOR: apj.Sort
    },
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
        tree[section].add_comp(comp_nm, add_instr[CREATOR](comp_val))
        return ADDED


def tree_contains(tree: aent.AQLObject, comp_nm: str) -> bool:
    return tree.contains(comp_nm)


def main():
    tree = create_tree()
    add_comp(tree, bqry.ORIGIN, '01/01/2020')
    add_comp(tree, bqry.FREQ, bqry.VALID_FREQ)
    add_comp(tree, aqry.ID, '200')
    add_comp(tree, apj.TITLE, 'A Title')
    add_comp(tree, apj.SORT, apj.ASC)
    add_comp(tree, apj.MISSING_DATA, DEF_MD)
    print(str(tree))
    result = tree.exec()
    print(result)


if __name__ == "__main__":
    main()
